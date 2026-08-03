#!/usr/bin/env node
/**
 * 可选工具：把目录内所有 .svg 渲染成同名 .png 预览（需要 `npm i sharp`）。
 * 仅用于快速目检；交付物是 SVG 本身，不依赖此脚本。
 *
 * 用法: node scripts/render_previews.js <svg目录>
 */
const sharp = require('sharp');
const fs = require('fs');
const path = require('path');

(async () => {
  const dir = process.argv[2];
  if (!dir) {
    console.error('usage: node render_previews.js <dir>');
    process.exit(1);
  }
  const files = fs.readdirSync(dir).filter((f) => f.endsWith('.svg'));
  for (const f of files) {
    const src = path.join(dir, f);
    const density = f.includes('contact_sheet') ? 60 : 120;
    await sharp(src, { density }).png().toFile(src.replace(/\.svg$/, '.png'));
  }
  console.log('rendered', files.length, 'files in', dir);
})().catch((e) => {
  console.error(e.message || e);
  process.exit(1);
});
