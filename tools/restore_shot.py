"""Restore the last known espresso to an empty CrowPanel display history."""

import argparse
import asyncio
from decimal import Decimal, InvalidOperation

from panel import arguments, find_action, panel_client, request, run


def tenths(value):
    try:
        ml = Decimal(value)
        if ml.is_finite() and Decimal("0.1") <= ml <= 5000 and ml * 10 == int(ml * 10):
            return int(ml * 10)
    except InvalidOperation:
        pass
    raise argparse.ArgumentTypeError("Use 0.1 to 5000 mL with at most one decimal place.")


async def restore(args):
    client = panel_client(args)
    await client.connect(login=True, log_errors=False)
    try:
        _, actions = await client.list_entities_services()
        action = find_action(actions, "mara_x_restore_shot", ["seconds", "tenths_ml"])
        try:
            await request(client, action, {"seconds": args.seconds, "tenths_ml": args.ml})
        except ValueError:
            raise SystemExit(
                "Restore declined. Check that the panel is online, the pump is off, "
                "the history is empty and the HA volume matches."
            ) from None
        print("Restored the last espresso on the panel.")
    finally:
        await client.disconnect()


if __name__ == "__main__":
    parser = arguments(__doc__)
    parser.add_argument("--seconds", type=int, required=True, help="Recorded shot time in whole seconds")
    parser.add_argument("--ml", type=tenths, required=True, help="Last shot volume in mL, e.g. 36.2")
    options = parser.parse_args()
    if not 3 <= options.seconds <= 3600:
        parser.error("Use a time between 3 and 3600 seconds.")
    run(asyncio.wait_for(restore(options), timeout=30))
