import {test} from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import vm from "node:vm";
const source=fs.readFileSync(new URL("../locale_memory_component/index.html",import.meta.url),"utf8").match(/<script>([\s\S]*?)<\/script>/)[1];
const origin="https://preview.example.invalid",KEY="network.ui.locale.v1";
function fixture(storage=new Map(),blocked=false){
 const events=[],parent={postMessage:(data,target)=>events.push({data,target})},listeners={};
 const sessionStorage={getItem:k=>storage.get(k)??null,setItem:(k,v)=>{if(blocked)throw Error("blocked");storage.set(k,v)}};
 vm.runInNewContext(source,{window:{parent,addEventListener:(k,fn)=>listeners[k]=fn},location:{origin},sessionStorage});
 const render=(args,override={})=>{listeners.message({source:parent,origin,data:{type:"streamlit:render",args},...override});return events.filter(e=>e.data.type==="streamlit:setComponentValue").at(-1)?.data.value;};
 return {events,render,storage};
}
test("tab locale only, restore after callback, explicit update",()=>{
 const a=fixture();
 assert.equal(a.render({action:"remember",locale:"zh-Hant",allowed:["en","zh-Hant","he"]}).locale,"zh-Hant");
 assert.deepEqual([...a.storage],[[KEY,"zh-Hant"]]);
 const b=fixture(a.storage);
 assert.equal(b.render({action:"restore",allowed:["en","zh-Hant","he"]}).locale,"zh-Hant");
 assert.equal(b.render({action:"remember",locale:"he",allowed:["en","he"]}).locale,"he");
 assert.deepEqual([...b.storage],[[KEY,"he"]]);
 assert(b.events.every(e=>e.target===origin));
});
test("invalid value, foreign message and storage failure never store or restore",()=>{
 const a=fixture();
 assert.equal(a.render({action:"remember",locale:"he",allowed:["he"]},{origin:"https://evil.invalid"}),undefined);
 assert.equal(a.render({action:"remember",locale:"he",allowed:["he"]},{source:{}}),undefined);
 assert.equal(a.render({action:"remember",locale:"token",allowed:["he"]}).ok,false);
 assert.equal(a.storage.size,0);
 const b=fixture(new Map([[KEY,"invalid"]]));
 assert.equal(b.render({action:"restore",allowed:["he"]}).locale,null);
 const c=fixture(new Map(),true);
 assert.equal(c.render({action:"remember",locale:"he",allowed:["he"]}).ok,false);
});
