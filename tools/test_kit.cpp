// Standalone C++17 checks for source isolation and live image handling.
#include "../esphome/crowpanel/braumeister/kit_panel.h"
#include <cassert>
#include <initializer_list>

using namespace kitview;

constexpr auto path = "/api/image_proxy/image.demo?token=";
constexpr auto origin = "http://ha.invalid";
const std::string hex(64, 'a');
const std::string url = path + hex;

static View connected() {
  View v;
  v.picture(url, path, origin);
  assert(v.url == origin + url);
  v.availability("2026-12-14T20:10:00+00:00");
  return v;
}

static void test_sources_and_late_frames() {
  View v = connected();
  assert(v.classic() && !v.kit() && !v.emulator());
  assert(!v.request(0, true));
  v.source = Source::Simulator;
  assert(v.emulator() && !v.classic() && !v.visible(1));
  v.source = Source::Kit;
  for (int i = 0; i < 9; ++i) assert(v.visible(i) == (i > 0 && i < 5));
  assert(!v.request(0, true));
  v.show(true);
  assert(v.state(0, false) == State::NoHA && !v.request(0, false));
  assert(v.request(0, true) && !v.request(5100, true));
  v.show(false);
  v.show(true);
  v.finish(true, 5500);
  assert(v.state(5500, true) == State::Connecting);
  assert(v.request(5500, true));
  v.disconnected();
  v.finish(true, 5600);
  assert(v.state(5600, true) == State::Offline && !v.request(40000, true));
}

static void test_freshness_and_retry() {
  View v = connected();
  v.source = Source::Kit;
  v.show(true);
  assert(v.request(0, true));
  v.finish(true, 100);
  assert(v.state(100, true) == State::Live && !v.request(4900, true));
  assert(v.request(5000, true));
  v.finish(false, 5100);
  assert(v.state(5200, true) == State::Delayed && !v.request(14999, true));
  assert(v.state(15100, true) == State::Failed);
  assert(v.request(16000, true));
  v.finish(true, 16200);
  assert(v.state(16200, true) == State::Live);
  v.availability("unavailable");
  assert(v.state(16300, true) == State::Offline);
  v.availability("online");
  assert(v.state(16400, true) == State::Connecting);
}

static void test_picture_and_rollover() {
  View v = connected();
  v.source = Source::Kit;
  v.show(true);
  for (auto bad : {url + "?extra", url + "#tail", "//other/" + url, std::string(path) + "../" + hex,
                   path + hex.substr(0, 31), url + "a", std::string(""), std::string("unavailable")}) {
    v.picture(bad, path, origin);
    assert(v.url.empty() && !v.request(40000, true));
  }
  v.picture(path + hex.substr(0, 32), path, origin);
  assert(v.request(0xFFFFFF00, true));
  v.finish(true, 0xFFFFFF04);
  assert(v.state(250, true) == State::Live && !v.request(600, true));
  assert(v.request(6000, true));
  v.availability("unavailable");
  v.finish(true, 6100);
  assert(v.state(6100, true) == State::Offline);
  v.availability("online");
  assert(v.state(6200, true) == State::Connecting);
  v.source = Source::Classic;
  v.show(false);
  assert(!v.request(20000, true));
}

int main() {
  test_sources_and_late_frames();
  test_freshness_and_retry();
  test_picture_and_rollover();
}
