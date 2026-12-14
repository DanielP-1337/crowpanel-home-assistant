#pragma once
#include <cstdint>
#include <string>
#include <string_view>

// The three sources share a navigation bar, never a command destination.
// No Home Assistant login token or kit password is stored on the display.
namespace kitview {
enum class Source : uint8_t { Classic, Simulator, Kit };
enum class State : uint8_t { NoHA, Offline, Connecting, Live, Delayed, Failed };

struct View {
  Source source = Source::Classic;
  bool active = false;
  bool online = false;
  bool busy = false;
  bool seen = false;
  bool failed = false;
  bool attempted = false;
  uint32_t generation = 0;
  uint32_t request_generation = 0;
  uint32_t last_good = 0;
  uint32_t last_attempt = 0;
  std::string url;

  bool classic() const { return source == Source::Classic; }
  bool emulator() const { return source == Source::Simulator; }
  bool kit() const { return source == Source::Kit; }
  bool visible(int page) const { return kit() && page >= 1 && page <= 4; }

  void invalidate() {
    ++generation;
    seen = failed = attempted = false;
  }

  void show(bool open) {
    if (active == open) return;
    active = open;
    invalidate();
  }

  void disconnected() {
    online = false;
    url.clear();
    invalidate();
  }

  // Accept only the rotating image URL for this specific entity. Neither
  // the host nor the HTTP path can be supplied by an entity attribute.
  void picture(std::string_view value, std::string_view prefix, const char *origin) {
    bool valid = value.size() >= prefix.size() + 32 && value.size() <= prefix.size() + 64 &&
                 value.substr(0, prefix.size()) == prefix;
    if (valid) {
      for (char c : value.substr(prefix.size())) {
        if (!((c >= '0' && c <= '9') || (c >= 'a' && c <= 'f') || (c >= 'A' && c <= 'F'))) {
          valid = false;
          break;
        }
      }
    }
    if (!valid) {
      if (!url.empty()) invalidate();
      url.clear();
      return;
    }
    url.assign(origin);
    url.append(value.data(), value.size());
  }

  void availability(std::string_view value) {
    const bool now = !value.empty() && value != "unknown" && value != "unavailable" &&
                     value != "None" && value != "null";
    if (online != now) invalidate();
    online = now;
  }

  bool request(uint32_t now, bool connected) {
    if (!active || !kit() || busy || !connected || !online || url.empty()) return false;
    if (attempted && now - last_attempt < (failed ? 10000U : 5000U)) return false;
    attempted = busy = true;
    last_attempt = now;
    request_generation = generation;
    return true;
  }

  void finish(bool ok, uint32_t now) {
    if (!busy) return;
    busy = false;
    if (generation != request_generation || !active || !kit() || !online) return;
    failed = !ok;
    if (ok) {
      seen = true;
      last_good = now;
    }
  }

  State state(uint32_t now, bool connected) const {
    if (!connected) return State::NoHA;
    if (!online || url.empty()) return State::Offline;
    if (seen && now - last_good < 15000U)
      return failed || now - last_good > 9000U ? State::Delayed : State::Live;
    if (seen || failed || (busy && now - last_attempt > 9000U)) return State::Failed;
    return State::Connecting;
  }
};
inline View view;
}  // namespace kitview
