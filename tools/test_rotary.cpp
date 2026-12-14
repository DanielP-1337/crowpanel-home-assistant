#define BM_TEST
#include "../esphome/crowpanel/braumeister/rotary.h"
#include <cassert>
#include <cstdio>

int main() {
  using namespace rund;
  brau::Softkeys k;
  Dial d(k);
  Frame f;
  const string rev(24,'a'), token(24,'b');
  f.wifi=f.ha=f.clock=f.online=true;
  f.step="Hauptmenü"; f.keys="EMSR"; f.flags="000"; f.code="101"; f.heat="h"; f.pump="p";
  assert(f.live() && f.screen().empty()); // Unpaired status display
  d.update(f,50);
  assert(!d.poll_due(400) && !k.begin(0,400) && !k.begin(1,400));
  assert(string(d.status())=="Nur Anzeige");
  d.down(Dial::Knob,420);
  assert(d.up(Dial::Knob,490)==-1 && d.info);
  d.down(Dial::Finger,780,210,120);
  assert(d.up(Dial::Finger,850)==-1 && !d.info);
  f.paired=true;
  assert(f.screen()=="101:EMSR:ph:000");
  uint32_t t=1000;
  auto update=[&](uint32_t wait=0) {t+=wait; d.update(f,t);};
  auto ready=[&](int mask) {
    update(500); assert(k.needs_view()); assert(k.begin(0,t));
    assert(k.finish(k.in_flight,t+20,"ready",rev,"","","",mask));
    update(500); assert(k.enabled(t));
  };
  auto click=[&](Dial::Input src,int x=0,int y=0,uint32_t hold=70) {
    update(250); d.down(src,t,x,y); update(hold); return d.up(src,t);
  };
  auto ask=[&](){
    update(350);
    for (int i=0; i<4 && d.selected!=2; ++i) d.turn(1);
    assert(d.selected==2);
    const int key=click(Dial::Knob);
    assert(key==3 && k.begin(key,t));
    assert(!k.begin(key,t+10));
    assert(!k.finish(k.in_flight,t+20,"confirm",token,"Heizung einschalten?","Prüfen.",""));
    update(30); assert(k.dialog() && !d.yes);
  };
  ready(15); assert(d.selected==0 && string(d.status())=="Tasten aktiv");

  // Follow the same main menu -> settings -> back path as the hardware check.
  auto navigate=[&](Dial::Input input) {
    const int key=click(input,220,370);
    assert(key==1 && k.begin(key,t));
    assert(!k.finish(k.in_flight,t+20,"confirmed","","","",""));
    update(30);
    assert(!k.mask && !d.poll_due(t));
  };
  assert(f.caption(d.selected,k)=="Einstellungen");
  navigate(Dial::Knob);
  f.code="8101"; f.keys="ADUS"; f.step="Einstellungen";
  ready(1);
  d.turn(1);
  assert(d.selected==0 && f.caption(d.selected,k)=="Zurück");
  navigate(Dial::Finger);
  f.code="101"; f.keys="EMSR"; f.step="Hauptmenü";
  ready(15);
  assert(f.status()=="Hauptmenü" && d.selected==0);

  d.turn(-1); assert(d.selected==3 && !k.busy());
  d.turn(1); assert(click(Dial::Finger,400,365)==-1 && d.selected==1);
  assert(click(Dial::Knob)==2);
  assert(click(Dial::Knob,0,0,1000)==-1 && d.info);
  update(); assert(!k.mask && k.screen.empty());
  d.turn(1);assert(d.brightness==80);
  assert(click(Dial::Knob)==-1 && !d.info);
  f.code="4006"; f.keys="APHT"; f.step="Manuell";
  ready(5);assert(d.selected==0);d.turn(1);assert(d.selected==2);
  ask();assert(click(Dial::Knob)==-1 && !k.dialog()); // default cancel
  ready(15);ask();d.turn(1);assert(click(Dial::Knob)==-1); // too early
  assert(k.dialog());update(350);assert(click(Dial::Knob)==7);
  assert(k.begin(7,t)); assert(!k.begin(7,t));
  assert(!k.finish(k.in_flight,t+10,"confirmed","","","",""));
  ready(15);ask();update(7501);assert(!k.dialog() && !k.mask);
  ready(15);ask();update(650);d.turn(1);d.down(Dial::Knob,t);f.ha=false;update(100);
  assert(d.up(Dial::Knob,t)==-1 && !k.dialog() && !k.mask && k.screen.empty());
  f.ha=true;ready(15);ask();update(750);assert(click(Dial::Finger,300,335)==7);
  k.leave();ready(15);d.down(Dial::Knob,t);d.turn(-1);update(70);assert(d.up(Dial::Knob,t)==-1);
  update(300);d.down(Dial::Knob,t);f.keys="ADUS";f.code="4007";update(50);
  assert(d.up(Dial::Knob,t)==-1 && !k.mask);
  ready(15);d.down(Dial::Finger,t,220,370);d.down(Dial::Knob,t+5);
  assert(d.up(Dial::Knob,t+60)==-1 && d.up(Dial::Finger,t+60)==-1);
  f.paired=false;update();assert(f.live() && k.screen.empty() && !k.mask);f.paired=true;
  f.off=true;update();assert(k.screen.empty() && !f.live());f.off=false;
  f.online=false;update();assert(k.screen.empty());f.online=true;
  f.clock=false;update();assert(k.screen.empty());f.clock=true;
  f.flags="";update();assert(k.screen.empty());
  assert(degrees(64.53f,"°C")=="64,5 °C" && degrees(number("unknown"),"°C")=="—");
  f.flags="000";update(3000);assert(!d.poll_due(t));
  update(300);assert(d.poll_due(t));assert(k.begin(0,t));
  assert(!k.finish(k.in_flight,t,"state_changed","","","",""));
  int reads=0;
  for(int i=1;i<=100;i++){
    update(100);
    if (!d.poll_due(t)) continue;
    assert(i%16==0 && k.begin(0,t) && k.pressed==0);
    ++reads;
    k.finish(k.in_flight,t,"state_changed","","","","");
  }
  assert(reads==6);
  puts("OK: 20L menu, live interlocks, encoder, touch, confirmation, timeout, brightness, bounded queries.");
}
