import { mkdir, copyFile, cp, stat } from 'node:fs/promises';
await mkdir('dist', {recursive:true});
for (const name of ['index.html','style.css','mobile.css','sw.js','.nojekyll']) await copyFile(name, `dist/${name}`);
for (const name of ['src','vendor']) await cp(name, `dist/${name}`, {recursive:true});
await stat('dist/vendor/three.module.js');
console.log('Static GitHub Pages artifact ready in dist/');
