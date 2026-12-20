import test from 'node:test';
import assert from 'node:assert/strict';
import {contactPayload,deliver,mountContact} from '../js/contact-delivery.mjs';
const id='bbd508c4-96c3-4f4a-af0f-198345e3e340';
const form=new FormData();
Object.entries({first:' Test ',last:' Owner ',email:'test@example.com',comments:'Synthetic fixture',client:'001'}).forEach(([k,v])=>form.set(k,v));
const body=contactPayload(form,id,'fixture-token');
const url='https://example.com/contact';
test('matches existing European Birch fields and relay site id',()=>{
 assert.equal(body.site,'europeanbirch.com'); assert.equal(body.name,'Test Owner');
 assert.equal(body.message,'Synthetic fixture\n\nClient number: 001'); assert.equal(body.inquiryId,id);
});
test('accepts only a 200 receipt with the exact ID',async()=>{
 const out=await deliver(url,body,async(_,options)=>{
  assert.equal(options.credentials,'omit'); assert.equal(options.redirect,'error');
  assert.equal(JSON.parse(options.body).inquiryId,id); return Response.json({ok:true,inquiryId:id});
 });
 assert.equal(out,'accepted');
});
test('wrong receipt, upstream outage and malformed reply are not successes',async()=>{
 for(const r of [Response.json({ok:true,inquiryId:'wrong'}),Response.json({ok:false,code:'delivery_unconfirmed'},{status:502}),new Response('unavailable',{status:503})])
  assert.equal(await deliver(url,body,async()=>r),'unknown');
 assert.equal(await deliver(url,body,async()=>{throw Error('offline');}),'unknown');
});
test('a definite validation rejection is not a success',async()=>{
 assert.equal(await deliver(url,body,async()=>Response.json({ok:false,code:'invalid'},{status:400})),'rejected');
});
test('no integration starts without validated configuration',()=>{
 assert.equal(mountContact({},null,{}),false);
 assert.equal(mountContact({}, {endpoint:'http://example.com/contact'}, {challenge(){}}),false);
 assert.equal(mountContact({}, {endpoint:'https://example.com/other'}, {challenge(){}}),false);
});
