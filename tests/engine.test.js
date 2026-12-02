import test from 'node:test';import assert from 'node:assert/strict';import {initial,intelligence,step,compare} from '../src/engine.js';
test('full healthy farm has bounded allocations',()=>{let s=initial();s.volume=5000;let a=intelligence(s);assert.ok(a.zones.reduce((v,z)=>v+z.allocation,0)<=a.budget+.001)});
test('empty tank cannot run',()=>{let s=initial();s.volume=0;assert.equal(intelligence(s).mode,'Emergency');assert.equal(step(s).volume,0)});
test('reserve and conservation over seven days',()=>{let s=initial(),r=step(s,168);assert.ok(r.volume>=s.reserve);assert.ok(r.zones.every(z=>z.moisture>=0&&z.moisture<=100))});
test('critical potatoes and olives gain urgency',()=>{for(let i of [1,2]){let s=initial(),before=intelligence(s).zones.find(z=>z.id===s.zones[i].id).score;s.zones[i].moisture=0;s.zones[i].since=100;assert.ok(intelligence(s).zones.find(z=>z.id===s.zones[i].id).score>before)}});
test('emergency manual control never consumes water',()=>{let s=initial();s.manual=true;s.stopped=true;s.zones[0].active=true;assert.equal(step(s).volume,s.volume)});
test('zero demand and unknown refill are finite safe cases',()=>{let s=initial();s.zones.forEach(z=>z.demand=0);s.refillDays=null;assert.equal(intelligence(s).daysRemaining,null);assert.equal(intelligence(s).shortage,null)});
test('wet crops receive no allocation',()=>{let s=initial();s.zones[0].moisture=100;assert.equal(intelligence(s).zones.find(z=>z.id==='a').allocation,0)});
test('fault stops consumption and refill restores eligibility',()=>{let s=initial();s.fault=true;assert.equal(step(s).volume,s.volume);s.fault=false;s.volume=5000;assert.notEqual(intelligence(s).mode,'Emergency')});
test('comparison is isolated and reproducible',()=>{let s=initial(),before=JSON.stringify(s);assert.deepEqual(compare(s),compare(s));assert.equal(JSON.stringify(s),before)});
test('water balance equals consumption',()=>{let s=initial(),r=step(s,24);assert.ok(Math.abs(s.volume-r.volume-r.history.reduce((v,x)=>v+x.used,0))<1e-8)});

test('manual irrigation caps delivery at target moisture storage',()=>{let s=initial();s.manual=true;s.zones[0].moisture=59.9;s.zones[0].active=true;let r=step(s);assert.ok(r.zones[0].moisture<=60);assert.ok(r.zones[0].total<30)});
