#define BM_TEST
#include "../esphome/crowpanel/braumeister/softkeys.h"
#include <cassert>
#include <cstdio>

int main() {
  using brau::Softkeys;
  static_assert(!brau::paired(""));
  static_assert(!brau::paired("replace-me"));
  assert(brau::paired((std::string(43,'a')+"=").c_str()));
  assert(!brau::paired((std::string(44,'a')+"=").c_str()));
  std::string manual="4006:APHT:ph:000", main="101:EMSR:ph:000", view(24,'a'), token(24,'b');
  Softkeys k;
  assert(!k.begin(0,0)); k.update(manual,1); assert(k.needs_view());
  auto ready=[&](uint32_t t,int mask=15) {
    k.update(manual,t);
    assert(k.begin(0,t)); assert(!k.begin(0,t+1));
    assert(k.finish(k.in_flight,t+50,"ready",view,"","","",mask));
    assert(!k.enabled(t+100) && k.enabled(t+501));
  };
  auto ask=[&](uint32_t t){
    ready(t);
    k.touch(t+520); assert(k.release(3,t+550)==3);
    assert(k.begin(3,t+550)); assert(!k.begin(3,t+555));
    k.finish(k.in_flight,t+610,"confirm",token,"Heizung einschalten?","","");
    assert(k.dialog() && !k.enabled(t+650));
    k.arm(t+700); assert(k.accept(t+1500)<0);
  };
  ask(30); k.arm(1800); k.cancel(); assert(k.accept(1801)<0);
  ask(2000); k.arm(3900); k.update(main,3910); assert(k.accept(3920)<0);
  ask(4000); k.arm(6000); k.leave(); assert(k.accept(6100)<0);
  ask(7000); k.update(manual,16000); assert(!k.dialog() && k.accept(16100)<0);
  ask(17000); k.arm(19500); assert(k.accept(19550)==7); assert(k.accept(19555)<0);
  assert(k.begin(7,19550)); assert(!k.begin(7,19560));
  assert(!k.finish(k.in_flight,19600,"confirmed","","","",""));
  ready(20000,1); k.touch(21000); assert(k.release(3,21100)<0);
  k.touch(21100); k.update(main,21150); assert(k.release(1,21200)<0);
  ready(22000); assert(k.begin(2,23000)); int old=k.in_flight; k.leave();
  k.finish(old,23300,"confirm",token,"Pumpe?","",""); assert(!k.dialog());
  ready(24000); assert(k.begin(1,25000)); k.update(manual,45100);
  assert(k.error && !k.enabled(45150)); k.update(manual,51000); assert(k.needs_view());
  ready(52000); assert(!k.finish(old,53500,"confirm",token,"Stale","","") && !k.dialog());
  std::puts("C++ physical-key tests passed");
}
