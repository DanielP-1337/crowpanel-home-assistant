#pragma once
#include <string>
#include <cstdint>
#include <cstdio>
#ifndef BM_TEST
#include "esphome/components/hmac_sha256/hmac_sha256.h"
#endif

namespace brau {
// Both public profiles ship with an empty value. Pairing requires a Base64-encoded 32-byte key.
constexpr bool paired(const char *key) {
  for (int i=0; i<43; ++i) {
    const char c=key[i];
    if (!((c>='A' && c<='Z') || (c>='a' && c<='z') || (c>='0' && c<='9') || c=='+' || c=='/'))
      return false;
  }
  return key[43]=='=' && key[44]=='\0';
}

// The physical keys never enter the emulator queue. No press survives loss of
// the displayed source, the current menu, the HA session or a page switch.
struct Softkeys {
  std::string screen, revision, token, question, hint, detail, captions[4], packet;
  uint32_t generation=1, finger=0, down=0, ready=0, asked=0, sent=0, cycle=0, checked=0;
  int sequence=0, in_flight=0, pressed=0, awaiting=0, mask=0;
  bool checking=false, refresh=true, confirm_down=false, error=false;
  bool dialog() const { return awaiting!=0 && !token.empty(); }
  bool busy() const { return in_flight!=0; }
  void clear_view() {
    generation++; finger=0; confirm_down=false; awaiting=0; pressed=0; mask=0;
    question.clear(); hint.clear(); token.clear(); detail.clear(); revision.clear();
    for(auto &c:captions) c.clear();
  }
  void leave() {
    clear_view(); screen.clear(); error=false; refresh=true; packet.clear();
  }
  void update(const std::string &current, uint32_t now) {
    if(current!=screen) {
      leave(); screen=current;
    }
    if(busy() && now-sent>=20000) finish(in_flight,now,"timeout","","","","");
    if(dialog() && now-asked>=7500) cancel();
    if(!busy() && !dialog() && !finger && now-checked>=(error?5000U:60000U)) refresh=true;
    if(finger && now-down>1800) finger=0;
  }
  void cancel() { clear_view(); refresh=true; error=false; }
  bool enabled(uint32_t now) const {
    return mask && !busy() && !dialog() && !refresh && !screen.empty() && now-ready>=350;
  }
  void touch(uint32_t now) {
    finger=enabled(now)?generation:0; down=now;
  }
  int release(int key,uint32_t now) {
    const bool ok=finger && finger==generation && now-down<=1800 && enabled(now);
    finger=0;
    if(!ok || key<1 || key>4 || !(mask&(1<<(key-1)))) return -1;
    return key;
  }
  void arm(uint32_t now) {
    confirm_down=dialog() && !busy() && now-asked>=600 && now-asked<7500;
  }
  int accept(uint32_t now) {
    bool ok=confirm_down && dialog() && !busy() && now-asked>=600 && now-asked<7500;
    confirm_down=false;
    return ok?awaiting+4:-1;
  }
  bool needs_view() const {
    return refresh && !screen.empty() && !busy() && !dialog();
  }
  bool begin(int key, uint32_t now) {
    if(key<0 || key>8 || busy() || screen.empty()) return false;
    if(key==0 && !needs_view()) return false;
    if(key>0 && key<=4 && (!enabled(now) || !(mask & (1<<(key-1))))) return false;
    if(key>4 && (!dialog() || key-4!=awaiting || now-asked>=7500)) return false;
    if(++sequence>=1000000000) sequence=1;
    checking=key==0; in_flight=sequence; cycle=generation; pressed=key;
    error=false; refresh=false; sent=now; finger=0; confirm_down=false;
    return true;
  }
#ifndef BM_TEST
  void sign(const char *secret, bool english, uint32_t timestamp, uint32_t r1, uint32_t r2) {
    char prefix[60], signature[65];
    snprintf(prefix,sizeof(prefix),"%s:%lu:%08lx%08lx:%d:",english?"cp1en":"cp1",(unsigned long)timestamp,
             (unsigned long)r1,(unsigned long)r2,pressed);
    packet=std::string(prefix)+screen+":"+(pressed==0?"-":pressed>4?token:revision);
    esphome::hmac_sha256::HmacSHA256 mac;
    mac.init(secret,std::char_traits<char>::length(secret));
    mac.add(packet.c_str(),packet.size()); mac.calculate(); mac.get_hex(signature);
    for(char &c:signature) if(c>='A' && c<='F') c=char(c+32);
    packet+=":"; packet+=signature;
  }
#endif
  bool finish(int request, uint32_t now, const std::string &result, const std::string &view,
              const std::string &title, const std::string &note, const std::string &label, int bits=0) {
    if(!request || request!=in_flight) return false;
    in_flight=0; packet.clear(); checked=now;
    if(cycle!=generation || screen.empty()) { refresh=true; return false; }
    const int key=pressed;
    clear_view(); refresh=false; ready=now;
    if(result=="ready" && !key && view.size()==24 && bits>0 && bits<=15) {
      revision=view; detail=label; mask=bits;
      return true;
    }
    if(result=="confirm" && key>=1 && key<=4 && view.size()==24 && !title.empty()) {
      awaiting=key; token=view; question=title; hint=note; asked=now;
      return false;
    }
    if(result=="confirmed" || result=="state_changed") refresh=true;
    else if(result!="read_only") error=true;
    return false;
  }
};
inline Softkeys physical;
} // namespace brau
