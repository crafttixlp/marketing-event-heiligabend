const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const root=process.argv[2],out=process.argv[3];const files=process.argv.slice(4);
const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2});
for(const f of files){const svg=fs.readFileSync(path.join(root,f),'utf8');
const m=svg.match(/viewBox="([\d.\s-]+)"/);const v=m[1].trim().split(/\s+/).map(Number);let w=v[2],h=v[3];const s=1400/Math.max(w,h);w=Math.round(w*s);h=Math.round(h*s);
await p.setViewportSize({width:w,height:h});
await p.goto('about:blank');
await p.goto('file:///tmp/work/blank.html');await p.setContent(`<html><body style="margin:0;background:#fff"><img src="file://${path.resolve(root,f)}" style="width:${w}px;height:${h}px;display:block"></body></html>`);
await p.waitForTimeout(150);
await p.screenshot({path:path.join(out,f.replace(/\//g,'__')+'.png'),omitBackground:false});}
await b.close();})();
