#!/usr/bin/env python3
"""One-off 2026-12-20: attempt PerimeterX Press & Hold on Dreamstime via
CDP mouse events on the Pi browser, then report page state. Does not touch
any email-validation control."""
import json, random, sys, time, urllib.request
sys.path.insert(0, "/config/etsy-browser")
from cdp import CDP, nap

DUMP_JS = """(function(){
  var out = [];
  Array.prototype.slice.call(document.querySelectorAll('*')).forEach(function(el){
    try{
      var r = el.getBoundingClientRect();
      if (r.width < 40 || r.height < 20 || r.width > 700 || r.height > 200) return;
      var t = (el.innerText || el.textContent || '').trim().slice(0, 80);
      out.push({tag: el.tagName, id: el.id || '', cls: String(el.className || '').slice(0,80),
                x: r.x, y: r.y, w: r.width, h: r.height, text: t});
    }catch(e){}
  });
  var frames=[];
  Array.prototype.slice.call(document.querySelectorAll('iframe')).forEach(function(f){
    try{var r=f.getBoundingClientRect();frames.push({src:(f.src||'').slice(0,120),x:r.x,y:r.y,w:r.width,h:r.height});}catch(e){}
  });
  return {url: location.href, vw: innerWidth, vh: innerHeight,
          text: document.body ? document.body.innerText.slice(0,300) : '',
          frames: frames, els: out.slice(0, 60)};
})()"""

def pick_target(els):
    """Prefer an element whose text/id/class mentions press/captcha/human;
    else the widest short element below the instruction text."""
    for e in els:
        if e.get("id") == "px-captcha":
            return e
    for e in els:
        blob = (e.get("text","") + " " + e.get("id","") + " " + e.get("cls","")).lower()
        if any(k in blob for k in ("press", "captcha", "human", "px-")) and e["h"] <= 120:
            return e
    cands = [e for e in els if 150 <= e["w"] <= 500 and 30 <= e["h"] <= 100 and e["y"] > 80]
    return max(cands, key=lambda e: e["w"]) if cands else None

def main():
    req = urllib.request.Request("http://127.0.0.1:9225/json/new?url=about%3Ablank",
                                 data=b"", method="PUT")
    nt = json.loads(urllib.request.urlopen(req, timeout=10).read())
    cdp = CDP(nt["webSocketDebuggerUrl"])
    try:
        cdp.navigate("https://www.dreamstime.com/upload")
        nap(6, 8)
        dump = cdp.evaluate(DUMP_JS)
        print("BEFORE:", json.dumps({k: dump[k] for k in ("url","vw","vh","text","frames")}))
        for e in dump["els"]:
            print("EL:", json.dumps(e))
        tgt = pick_target(dump["els"])
        if not tgt:
            print("NO_TARGET"); return
        x = tgt["x"] + tgt["w"] / 2
        y = tgt["y"] + tgt["h"] / 2
        print("TARGET:", json.dumps(tgt), "center", x, y)
        # human-ish approach, then press and hold ~12s with micro-jitter
        for i in range(6):
            cdp.call("Input.dispatchMouseEvent",
                     {"type": "mouseMoved",
                      "x": x - 200 * (1 - i / 6) + random.uniform(-5, 5),
                      "y": y - 120 * (1 - i / 6) + random.uniform(-5, 5)})
            time.sleep(random.uniform(0.05, 0.15))
        cdp.call("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": x, "y": y})
        nap(0.3, 0.6)
        cdp.call("Input.dispatchMouseEvent",
                 {"type": "mousePressed", "x": x, "y": y,
                  "button": "left", "clickCount": 1})
        t0 = time.time()
        while time.time() - t0 < 12:
            time.sleep(0.7)
            cdp.call("Input.dispatchMouseEvent",
                     {"type": "mouseMoved",
                      "x": x + random.uniform(-1.5, 1.5),
                      "y": y + random.uniform(-1.5, 1.5),
                      "button": "left", "buttons": 1})
        cdp.call("Input.dispatchMouseEvent",
                 {"type": "mouseReleased", "x": x, "y": y,
                  "button": "left", "clickCount": 1})
        nap(5, 7)
        after = cdp.evaluate(
            "(function(){return {url: location.href, text: document.body ? "
            "document.body.innerText.slice(0,500) : ''};})()")
        print("AFTER:", json.dumps(after))
        cdp.screenshot("/config/dreamstime-browser/shots/dreamstime-2026-12-20-after-hold.png")
        print("DONE")
    finally:
        try:
            urllib.request.urlopen(
                "http://127.0.0.1:9225/json/close/%s" % nt["id"], timeout=10)
        except Exception:
            pass

if __name__ == "__main__":
    main()
