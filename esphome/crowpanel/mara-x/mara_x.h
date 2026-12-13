// Mara X CrowPanel integration. Both dial faces use the original card artwork.
/*!
 * SPDX-License-Identifier: MIT
 * MIT License
 *
 * Copyright (c) 2026 DanielP-1337 and Mara X Display Card contributors
 * Copyright (c) 2025 Speidel Braumeister Home Assistant Integration Contributors
 *
 * Permission is hereby granted, free of charge, to any person obtaining a copy
 * of this software and associated documentation files (the "Software"), to deal
 * in the Software without restriction, including without limitation the rights
 * to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
 * copies of the Software, and to permit persons to whom the Software is
 * furnished to do so, subject to the following conditions:
 *
 * The above copyright notice and this permission notice shall be included in all
 * copies or substantial portions of the Software.
 *
 * THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
 * IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
 * FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
 * AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
 * LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
 * OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
 * SOFTWARE.
*/
#pragma once
#include <cmath>
#include <cstdint>
#include <cstring>
#include <cstdio>
#include <cstdlib>

// State shared by the Home Assistant callbacks and the LVGL page. All times are
// monotonic milliseconds. No action is dispatched from a sensor callback.
namespace mara {
constexpr int OVERVIEW = 5, SHOT = 6, WATER = 7, POWER = 8;
constexpr float MIN_FLOW = 1.0f, MAX_FLOW = 1.4f, SCALE = 6.0f;
constexpr uint32_t MIN_SHOT = 3000, HOLD = 8000, WINDOW = 2000;
enum class Kind { Unknown, Flow, Steam, HotWater };
inline int bit(const char *s) {
  return !strcmp(s,"on") ? 1 : !strcmp(s,"off") ? 0 : -1;
}
inline double number(const char *s) {
  char *end=nullptr;
  double value=std::strtod(s,&end);
  return end != s && !*end && std::isfinite(value) ? value : NAN;
}
inline Kind activity(const char *s) {
  if (strstr(s,"Hot Water")) return Kind::HotWater;
  if (strstr(s,"Steam")) return Kind::Steam;
  if (strstr(s,"Water Flow")) return Kind::Flow;
  return Kind::Unknown;
}
inline bool is_auxiliary(Kind kind) {
  return kind == Kind::Steam || kind == Kind::HotWater;
}
// Piecewise constant integration over the most recent two seconds.
struct Window {
  struct Sample {uint32_t t; float rate;} samples[40]{};
  unsigned count=0;
  void trim(uint32_t now) {
    unsigned n=0;
    while (n+1<count && now-samples[n+1].t>=WINDOW) ++n;
    if(n) {count-=n; memmove(samples,samples+n,count*sizeof(Sample));}
    if(count && now-samples[0].t>WINDOW) samples[0].t=now-WINDOW;
  }
  void add(uint32_t now, float rate) {
    if(!std::isfinite(rate) || rate<0) {count=0; return;}
    trim(now);
    if(count && samples[count-1].t==now) {samples[count-1].rate=rate; return;}
    if(count && samples[count-1].rate==rate) return;
    if(count==40) memmove(samples,samples+1,(--count)*sizeof(Sample));
    samples[count++]={now,rate};
  }
  float mean(uint32_t now) {
    if(!count) return NAN;
    trim(now);
    uint32_t duration=now-samples[0].t;
    if(!duration) return samples[0].rate;
    float sum=0;
    for(unsigned i=0;i<count;++i)
      sum+=samples[i].rate*((i+1<count?samples[i+1].t:now)-samples[i].t);
    return sum/duration;
  }
};
struct Tracker {
  Window flow;
  double counter=NAN, base=NAN;
  Kind mode=Kind::Unknown, run=Kind::Unknown;
  int pump=-1;
  bool running=false, hold=false, complete=false, per_second=false, unit_ok=true;
  uint32_t start=0, stop=0;
  int auto_view=0;
  void set_total(double n) {
    if(!(n>=0) || n<counter) base=NAN;
    counter=n>=0?n:NAN;
  }
  void set_mode(Kind k) {
    mode=k;
    if(running && (is_auxiliary(k) || (k==Kind::Flow && run==Kind::Unknown))) run=k;
  }
  void set_unit(const char *unit) {
    per_second=!strcmp(unit,"ml/s") || !strcmp(unit,"mL/s");
    unit_ok=per_second || !strcmp(unit,"ml/min") || !strcmp(unit,"mL/min") || !*unit;
  }
  void set_flow(uint32_t now,double n) {
    if(running) flow.add(now,unit_ok ? float(per_second ? n : n/60.0) : NAN);
  }
  // Store elapsed time and tenths of a milliliter together in one preference.
  // Never count a partial shot when a panel joins during a running pump.
  void set_pump(int next,uint32_t now,uint64_t &last,int page) {
    if(next==pump) return;
    const int old=pump;
    pump=next;
    if(next==1) {
      running=true; complete=old==0; base=complete?counter:NAN;
      start=now; run=mode; flow.count=0; hold=false;
      auto_view=page>=OVERVIEW?SHOT:0;
    } else if(running) {
      const auto elapsed=now-start;
      const double ml=counter-base;
      const bool valid=next==0 && complete && run==Kind::Flow && elapsed>=MIN_SHOT &&
                       ml>=0.05 && ml<100000 && elapsed<86400000UL;
      if(valid) last=(uint64_t(elapsed)<<32) | uint32_t(ml*10+0.5);
      stop=now; running=false; flow.count=0;
      hold=page==SHOT && valid;
      auto_view=page==SHOT && !valid?OVERVIEW:0;
    }
  }
  int navigation(int page,uint32_t now) {
    int target=auto_view; auto_view=0;
    if(page<OVERVIEW) {hold=false; return 0;}
    if(hold && now-stop>=HOLD) {hold=false; if(page==SHOT) return OVERVIEW;}
    return target==page?0:target;
  }
  void manual() {hold=false; auto_view=0;}
  void disconnect() { *this=Tracker{}; }
};
// Only an explicit second touch can return a command. Recheck the page, the
// observed initial state, the HA connection and the timeout before dispatch.
struct Power {
  int plug=-1, target=-1, pending=-1;
  uint32_t since=0;
  bool error=false;
  void observe(int value) {
    if(plug!=value) {target=-1; error=false;}
    plug=value;
    if(plug==pending || plug<0) pending=-1;
  }
  void leave() {target=-1; error=false;}
  void tick(bool online,int page,uint32_t now) {
    if(!online) {observe(-1); leave(); return;}
    if(page!=POWER || now-since>=12000) target=-1;
    if(pending>=0 && now-since>=8000) {pending=-1; error=true;}
  }
  void ask(bool online,int page,uint32_t now) {
    if(online && page==POWER && plug>=0 && pending<0 && target<0) {
      target=1-plug; since=now; error=false;
    }
  }
  int confirm(bool online,int page,uint32_t now) {
    tick(online,page,now);
    if(target<0 || plug!=1-target || pending>=0 || now-since<350) return -1;
    pending=target; target=-1; since=now;
    return pending;
  }
};
inline Power power;
inline Tracker tracker;
inline bool received=false;
inline float live_hand=NAN, avg_hand=NAN;
inline bool rated=true;
inline int press_result=-1;
inline void disconnected() {
  received=false; tracker.disconnect(); power=Power{}; press_result=-1;
}
}  // namespace mara
