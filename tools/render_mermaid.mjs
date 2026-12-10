// Render trusted public Markdown Mermaid fences; dependencies live outside checkout.
import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const temporary = mkdtempSync(join(tmpdir(), 'portfolio-mermaid-'));
const paths = execFileSync('git', ['ls-files', '--cached', '--others', '--exclude-standard', '-z'], {cwd:root,encoding:'utf8'}).split('\0').filter(p=>p.endsWith('.md'));
const sources=[];
for(const path of new Set(paths)) {
 const text=readFileSync(join(root,path),'utf8');
 for(const match of text.matchAll(/```mermaid\n([\s\S]*?)\n```/g)) sources.push({path,code:match[1]});
}
const browser={args:['--no-sandbox','--disable-setuid-sandbox']};
if(process.env.CHROME_BIN) browser.executablePath=process.env.CHROME_BIN;
const browserFile=join(temporary,'browser.json');writeFileSync(browserFile,JSON.stringify(browser));
for(const theme of ['light','dark']) {
 const dark=theme==='dark', bg=dark?'#101827':'#ffffff';
 const config=join(temporary,`config-${theme}.json`);
 writeFileSync(config,JSON.stringify({theme:'base',htmlLabels:false,securityLevel:'strict',themeVariables:{
  fontFamily:'Arial, Helvetica, sans-serif',fontSize:'16px',background:bg,
  primaryColor:dark?'#203a56':'#eaf3fc',primaryTextColor:dark?'#f3f7fc':'#142c44',
  primaryBorderColor:dark?'#81b7ed':'#487da9',lineColor:dark?'#a1bdd8':'#54718c',
  textColor:dark?'#f3f7fc':'#142c44',clusterBkg:dark?'#162234':'#f7f9fc',
  clusterBorder:dark?'#647e9b':'#b2c4d5',edgeLabelBackground:bg
 },flowchart:{htmlLabels:false,curve:'basis'}}));
 for(const [i,source] of sources.entries()) {
  const input=join(temporary,`diagram-${i}.mmd`),output=join(temporary,`diagram-${i}-${theme}.svg`);
  writeFileSync(input,source.code);
  execFileSync(process.env.MMDC||'mmdc',['-i',input,'-o',output,'-c',config,'-p',browserFile,'-b',bg,'-q'],{stdio:'pipe',timeout:60000});
  if(/<foreignObject|<script[ >]|Syntax error in text|Parse error on line/.test(readFileSync(output,'utf8')))throw new Error(`Unsafe/invalid SVG: ${source.path}`);
  console.log(`PASS ${source.path} (${theme})`);
 }
}
console.log(`PASS ${sources.length} diagrams in both themes; output ${temporary}`);
