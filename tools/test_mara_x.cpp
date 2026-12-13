// C++17 host checks. No ESPHome, hardware or Home Assistant connection required.
#include "../esphome/crowpanel/mara-x/mara_x.h"
#include <cassert>
#include <initializer_list>

using namespace mara;

static void test_shot_and_navigation() {
  Tracker t;
  uint64_t last = 0;
  t.set_total(1250);
  t.set_pump(0, 0, last, OVERVIEW);
  t.set_pump(1, 100, last, OVERVIEW);
  assert(t.navigation(OVERVIEW, 100) == SHOT);
  t.set_mode(activity("Water Flow"));
  t.set_flow(100, 60);  // mL/min
  t.set_flow(1100, 120);
  assert(std::fabs(t.flow.mean(2100) - 1.5) < .001);
  assert(std::fabs(t.flow.mean(2600) - 1.75) < .001);
  t.set_total(1286.2);
  t.set_pump(0, 30100, last, SHOT);
  assert((last >> 32) == 30000 && uint32_t(last) == 362);
  assert(!t.navigation(SHOT, 38099));
  assert(t.navigation(SHOT, 38100) == OVERVIEW);

  // The timer works across millis() wrap. A manual selection takes precedence.
  t.set_pump(1, 0xfffffff0u, last, SHOT);
  t.set_unit("mL/s");
  t.set_flow(0xfffffff0u, 1.25);
  assert(t.flow.mean(1000) == 1.25);
  t.set_total(1291.2);
  t.set_pump(0, 3984, last, SHOT);
  assert((last >> 32) == 4000 && uint32_t(last) == 50);
  t.manual();
  assert(!t.navigation(SHOT, 14000));
}

static void test_history_protection() {
  constexpr uint64_t saved = (uint64_t(30000) << 32) | 360;
  for (int page : {0, 1, 4}) {
    Tracker t;
    uint64_t last = saved;
    t.set_total(1000);
    t.set_mode(Kind::Flow);
    t.set_pump(0, 0, last, page);
    t.set_pump(1, 100, last, page);
    assert(!t.navigation(page, 101));
    t.set_total(1003);
    t.set_pump(0, 3099, last, page);
    assert(last == saved);
  }

  enum Case { HOT, STEAM, RESET, MISSING, LOST, JOINED, NO_ACTIVITY, NO_VOLUME };
  for (auto scenario : {HOT, STEAM, RESET, MISSING, LOST, JOINED, NO_ACTIVITY, NO_VOLUME}) {
    Tracker t;
    uint64_t last = saved;
    t.set_total(1000);
    if (scenario != JOINED) t.set_pump(0, 0, last, OVERVIEW);
    t.set_pump(1, 100, last, OVERVIEW);
    if (scenario == HOT) t.set_mode(activity("Hot Water"));
    if (scenario == STEAM) t.set_mode(activity("Steam"));
    if (scenario == RESET) t.set_total(0);
    if (scenario == MISSING) t.set_total(NAN);
    if (scenario != NO_ACTIVITY) t.set_mode(Kind::Flow);
    if (scenario != NO_VOLUME) t.set_total(1030);
    t.set_pump(scenario == LOST ? -1 : 0, 30100, last, SHOT);
    assert(last == saved);
    assert(t.navigation(SHOT, 30100) == OVERVIEW);
  }
}

static void test_plug_confirmation() {
  Power p;
  p.ask(true, POWER, 1);
  assert(p.target == -1);  // No reported state.
  p.observe(0);
  p.ask(true, POWER, 100);
  assert(p.target == 1);
  assert(p.confirm(true, POWER, 200) == -1);  // Accidental double tap.
  assert(p.confirm(true, POWER, 500) == 1);
  assert(p.confirm(true, POWER, 900) == -1);
  p.tick(true, POWER, 8500);
  assert(p.error);
  p.ask(true, POWER, 9000);
  p.observe(1);  // Someone changed the plug while the dialog was open.
  assert(p.confirm(true, POWER, 10000) == -1);
  p.ask(true, POWER, 12000);
  assert(p.confirm(true, POWER, 24000) == -1);
  p.ask(true, POWER, 25000);
  assert(p.confirm(true, WATER, 26000) == -1);
  p.ask(true, POWER, 27000);
  p.leave();
  assert(p.confirm(true, POWER, 28000) == -1);
  p.ask(true, POWER, 29000);
  assert(p.confirm(false, POWER, 30000) == -1);
  p.observe(1);
  p.ask(true, POWER, 31000);
  assert(p.confirm(true, POWER, 32000) == 0);
  p.observe(0);
  assert(p.pending == -1 && !p.error);
}

int main() {
  test_shot_and_navigation();
  test_history_protection();
  test_plug_confirmation();
  puts("Mara X tests passed");
}
