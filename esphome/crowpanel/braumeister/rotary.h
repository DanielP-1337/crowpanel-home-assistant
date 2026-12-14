#pragma once
#include "softkeys.h"
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <cstring>

namespace rund {
using std::string;

inline string clean(const char *v) {
  if (!v || !*v || !strcmp(v,"unknown") || !strcmp(v,"unavailable") ||
      !strcmp(v,"None") || !strcmp(v,"null")) return {};
  return v;
}

inline float number(const string &s) {
  char *end=nullptr;
  const float v=strtof(s.c_str(),&end);
  return !s.empty() && end && !*end && std::isfinite(v) && v>=-99 && v<=999 ? v : NAN;
}

inline string degrees(float v, const string &unit) {
  if (!std::isfinite(v)) return "—";
  char out[32];
  snprintf(out,sizeof(out),"%.1f",v);
  if (auto *dot=strchr(out,'.')) *dot=',';
  return string(out)+(unit=="°F" || unit=="F" ? " °F":" °C");
}

struct Frame {
  bool wifi=false, ha=false, clock=false, paired=false, off=false, online=false, alarm=false;
  string step, code, keys, flags, pump, heat, recipe, unit, set_unit, phase;
  float temp=NAN, target=NAN;
  bool live() const { return wifi && ha && !off && online && !step.empty(); }
  string screen() const {
    if (!live() || !paired || !clock || code.empty() || code.size()>5 || code=="0" ||
        code.find_first_not_of("0123456789")!=string::npos || keys.size()!=4 ||
        flags.size()!=3 || pump.size()!=1 || heat.size()!=1) return {};
    return code+":"+keys+":"+pump+heat+":"+flags;
  }
  string status() const {
    if (!wifi) return "WLAN verbinden";
    if (!ha) return "Warte auf HA";
    if (off) return "Kessel aus";
    if (!live()) return "Kessel offline";
    if (alarm) return "Alarm am Gerät";
    if (code=="101") return "Hauptmenü";
    if (code=="4006") return "Manuell";
    if (code=="4007") return "Solltemperatur";
    if (code=="2015") return "Rezept auswählen";
    if (code=="8101") return "Einstellungen";
    if (code=="6010") return "Rezepte";
    return step;
  }
  string caption(int i, const brau::Softkeys &keys_state) const {
    if (i<0 || i>=4 || keys.size()!=4) return "";
    if (!keys_state.captions[i].empty()) return keys_state.captions[i];
    switch(keys[i]) {
      case 'E': return "Einstellungen";
      case 'M': return "Manuell";
      case 'R': return "Rezept";
      case 'F': return "Fortsetzen";
      case 'S': return code=="101" ? "Braustart" : code=="4007" ? "Übernehmen" : "Auswählen";
      case 'A': return code=="8101" || code=="6010" || code=="2015" ? "Zurück" : "Abbruch";
      case 'P': return "Pumpe";
      case 'H': return "Heizung";
      case 'T': return "Temperatur";
      case 'D': return code=="4007" ? "Sollwert  −" : "Ab";
      case 'U': return code=="4007" ? "Sollwert  +" : "Auf";
      default: return "";
    }
  }
};

// A press is bound to the exact menu and focused action seen at its start.
// Turning the ring never generates a HA request, even with the knob held.
struct Dial {
  brau::Softkeys &k;
  Frame frame;
  int selected=-1, brightness=75;
  bool info=false, yes=false, started=false;
  uint32_t generation=0, press_at=0, inhibit=0;
  uint32_t changed_at=0;
  enum Input { Idle, Knob, Finger } source=Idle;
  enum Intent { None, Action, Cancel, Confirm, Info, Left, Right } intent=None;
  uint32_t press_view=0;
  int press_key=-1;
  explicit Dial(brau::Softkeys &control): k(control) {}
  const char *status() const {
    if (k.screen.empty()) return "Nur Anzeige";
    if (k.busy()) return k.checking ? "Prüfe …" : "Sende …";
    if (k.dialog()) return "Rückfrage";
    if (k.error) return "Nicht bestätigt";
    if (k.refresh) return "Prüfe …";
    return k.mask ? "Tasten aktiv" : "Nur Anzeige";
  }
  // The bridge often answers before HA has published all the menu attributes.
  // Only a new read (key 0) may be retried, after both cooldowns.
  bool poll_due(uint32_t now) const {
    return !info && k.needs_view() && now-changed_at>=300U &&
           (!k.checked || now-k.checked>=1600U);
  }
  bool ready(int i) const {
    return i>=0 && i<4 && (k.mask & (1<<i)) && !frame.caption(i,k).empty();
  }
  void drop() {
    intent=None; k.finger=0; k.confirm_down=false;
  }
  void update(const Frame &next,uint32_t now) {
    frame=next;
    const auto view=info ? string{} : frame.screen();
    const bool changed=view!=k.screen;
    k.update(view,now);
    if (changed) {selected=-1; changed_at=now;}
    if (generation!=k.generation) {
      generation=k.generation; yes=false; drop();
    }
    if (k.mask && !ready(selected)) {
      selected=-1;
      for(int i=0;i<4;i++) if(ready(i)){selected=i;break;}
    }
    if (source!=Idle && now-press_at>4000) { drop(); source=Idle; }
    started=true;
  }
  void turn(int dir) {
    if (!started || !dir) return;
    if (source!=Idle) { drop(); return; }
    if (info) { brightness=std::min(100,std::max(10,brightness+5*dir)); return; }
    if (k.busy()) return;
    if (k.dialog()) {yes=dir>0; return;}
    if (!k.mask) return;
    for(int i=1;i<=4;i++) {
      const int pos=(selected+4+dir*i)%4;
      if (ready(pos)) {selected=pos; break;}
    }
  }
  void down(Input input,uint32_t now,int x=0,int y=0) {
    if (!started || (inhibit && now-inhibit<230)) return;
    if (source!=Idle) { drop(); return; }
    source=input; press_at=now; press_view=k.generation; press_key=selected;
    intent=None;
    const bool knob=input==Knob;
    if (info) { intent=Info; return; }
    if (k.busy()) return;
    if (k.dialog()) {
      if (!knob && (y<305 || y>375 || x<72 || x>408 || (x>232 && x<248))) return;
      if (knob ? yes : x>240) { k.arm(now); intent=Confirm; }
      else intent=Cancel;
      return;
    }
    if (!knob && y<325) {intent=Info;return;}
    if (!knob && (y<338 || y>412 || x<55 || x>425)) return;
    if (!k.enabled(now) || !ready(selected)) {
      if (k.screen.empty() || (!k.mask && !k.refresh)) intent=Info;
      return;
    }
    if (!knob && x<122) {intent=Left;return;}
    if (!knob && x>358) {intent=Right;return;}
    k.touch(now); intent=Action;
  }
  int up(Input input,uint32_t now) {
    if (source!=input) return -1;
    source=Idle; inhibit=now;
    const auto act=intent; intent=None;
    if (act==None || press_view!=k.generation || k.busy() || now-press_at>3500) {
      drop();return -1;
    }
    if (act==Info || (input==Knob && !k.dialog() && now-press_at>=850)) {
      drop(); info=!info; selected=-1; k.leave(); return -1;
    }
    if (now-press_at>=850) { drop(); return -1; }
    switch (act) {
      case Left: turn(-1); break;
      case Right: turn(1); break;
      case Cancel: k.cancel(); yes=false; break;
      case Confirm: return k.accept(now);
      case Action: if(ready(selected) && selected==press_key) return k.release(selected+1,now); break;
      default: break;
    }
    return -1;
  }
};
inline Dial dial{brau::physical};
}  // namespace rund
