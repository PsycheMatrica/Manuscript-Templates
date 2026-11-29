// Copyright 2026 GyeongCheol Cho. CC BY-NC-SA 4.0.
// Dependencies: marked and playwright. Set MANUSCRIPT_NODE_MODULES if needed.
const fs=require('fs'),path=require('path'),{createRequire}=require('module'),{pathToFileURL}=require('url');
const req=process.env.MANUSCRIPT_NODE_MODULES?createRequire(path.join(process.env.MANUSCRIPT_NODE_MODULES,'entry.js')):require;
(async()=>{
 const {marked}=await import(pathToFileURL(req.resolve('marked')).href);
 const {chromium}=req('playwright');
 const candidates=[process.env.CHROME_PATH,chromium.executablePath(),'C:/Program Files/Google/Chrome/Application/chrome.exe','C:/Program Files (x86)/Google/Chrome/Application/chrome.exe'].filter(Boolean);
 const executablePath=candidates.find(p=>fs.existsSync(p));if(!executablePath)throw new Error('Install a Playwright Chromium runtime or set CHROME_PATH');
 const browser=await chromium.launch({headless:true,executablePath});
 const base=path.resolve(__dirname,'templates/APA7/Methodological-Paper/docs');
 const scratch=path.resolve(__dirname,'../guide-qa');fs.mkdirSync(scratch,{recursive:true});
 for(const lang of ['en','ko']){
  let html=marked.parse(fs.readFileSync(path.join(base,`README.${lang}.md`),'utf8'));
  html=html.replace(/<p><img src="([^"]+)" alt="([^"]*)"><\/p>\s*<p><em>([\s\S]*?)<\/em><\/p>/g,(_,src,alt,cap)=>`<figure><img src="${src}" alt="${alt}"><figcaption>${cap}</figcaption></figure>`);
  html=html.replace(/href="([^"#][^"]*)"/g,(_,target)=>{
   if(/^(https?:|mailto:)/.test(target))return `href="${target}"`;
   let url;
   if(target.startsWith('README.'))url=`https://github.com/PsycheMatrica/Manuscript-Templates/blob/v1.0.0/templates/APA7/Methodological-Paper/docs/APA7_User_Guide.${target.includes('.ko.')?'ko':'en'}.pdf`;
   else if(target.includes('.dotx'))url='https://github.com/PsycheMatrica/Manuscript-Templates/blob/v1.0.0/templates/APA7/Methodological-Paper/APA7_Methodological_Paper.dotx';
   else if(target.includes('LICENSE'))url='https://github.com/PsycheMatrica/Manuscript-Templates/blob/v1.0.0/LICENSE.txt';
   else throw new Error('Unhandled PDF link: '+target);
   return `href="${url}"`;
  });
  const css=`@page{size:A4;margin:17mm 18mm 18mm}*{box-sizing:border-box}body{font-family:Arial,'Malgun Gothic',sans-serif;font-size:10pt;line-height:1.55;color:#181818}h1{font-size:23pt;line-height:1.25;margin:0 0 5mm}h2{font-size:16pt;margin:8mm 0 3mm;break-after:avoid}h3{font-size:12pt;margin:6mm 0 2mm;break-after:avoid}p{margin:2.5mm 0}ul,ol{padding-left:6mm;margin:3mm 0}li{margin:1.5mm 0;break-inside:avoid}a{color:#174d82;text-decoration:underline;overflow-wrap:anywhere}code{font-family:Consolas,'Malgun Gothic',monospace;font-size:9pt;background:#f1f3f5;padding:0 .6mm}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f1f3f5;padding:3mm;break-inside:avoid}table{border-collapse:collapse;width:100%;margin:4mm 0;break-inside:avoid}th,td{border:1px solid #c8c8c8;padding:2mm;text-align:left}th{background:#eef1f4}figure{margin:5mm 0;break-inside:avoid}figure img{display:block;width:100%;height:auto;margin:0;max-height:100mm;object-fit:contain}figcaption{font-size:8.5pt;line-height:1.45;color:#444;margin:2mm 0 0}p,li{orphans:2;widows:2}`;
  const doc=`<!doctype html><html lang="${lang}"><head><meta charset="utf-8"><base href="${pathToFileURL(base+path.sep).href}"><title>APA 7 ${lang==='en'?'User Guide':'사용자 안내서'}</title><style>${css}</style></head><body>${html}</body></html>`;
  const htmlPath=path.join(scratch,`guide.${lang}.html`);fs.writeFileSync(htmlPath,doc);
  const page=await browser.newPage();await page.goto(pathToFileURL(htmlPath).href);await page.evaluate(()=>document.fonts.ready);await page.waitForFunction(()=>Array.from(document.images).every(i=>i.complete&&i.naturalWidth>0));
  await page.pdf({path:path.join(base,`APA7_User_Guide.${lang}.pdf`),printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:`<div style="width:100%;font-family:Arial;font-size:8px;color:#777;text-align:center">APA 7 · ${lang==='en'?'User Guide':'사용자 안내서'} · v1.0.0 · <span class="pageNumber"></span> / <span class="totalPages"></span></div>`,preferCSSPageSize:true});
  console.log(`Printed ${lang}; original diagrams=${await page.locator('img').count()}`);await page.close();
 }
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
