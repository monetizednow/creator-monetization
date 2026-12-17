#!/usr/bin/env node
import { parseArgs } from 'node:util';
import * as m from './index.js';

const N = { type: 'string' };
const COMMANDS = {
  'youtube-check': [m.youtubeEligibility, { subscribers: N, 'watch-hours': N, 'shorts-views': N, date: N }],
  'tiktok-check': [m.tiktokEligibility, { followers: N, 'views-30-days': N, country: N }],
  'youtube-earnings': [m.youtubeEarnings, { views: N, niche: N, format: N, 'mixed-audience': { type: 'boolean' } }],
  'tiktok-earnings': [m.tiktokEarnings, { views: N, 'qualified-percent': N }],
  engagement: [m.engagementRate, { followers: N, views: N, likes: N, comments: N, shares: N, saves: N }],
  'watch-hours': [m.watchHoursForecast, { 'current-hours': N, 'views-per-video': N, 'minutes-per-view': N, 'videos-per-week': N, target: N, date: N }],
};
const help = `Creator monetization calculators for YouTube and TikTok

Usage: monetizednow <command> [options]

${Object.entries(COMMANDS).map(([name, [, o]]) => `  ${name.padEnd(17)} ${Object.entries(o).map(([k, v]) => `--${k}${v.type === 'boolean' ? '' : ' <value>'}`).join(' ')}`).join('\n')}

Example: monetizednow youtube-check --subscribers 800 --watch-hours 3500
Docs: https://monetizednow.github.io/creator-monetization`;

const [command, ...rest] = process.argv.slice(2);
if (!command || command === 'help' || command === '--help' || command === '-h') {
  console.log(help);
} else if (!Object.hasOwn(COMMANDS, command)) {
  console.error(`Unknown command: ${command}\n\n${help}`);
  process.exitCode = 1;
} else {
  try {
    const [fn, options] = COMMANDS[command];
    const { values } = parseArgs({ args: rest, options });
    const args = Object.fromEntries(Object.entries(values).map(([k, v]) => [k.replace(/-([a-z0-9])/g, (_, c) => c.toUpperCase()), v]));
    if (args.mixedAudience) { args.topMarketAudience = false; delete args.mixedAudience; }
    console.log(JSON.stringify(fn(args), null, 2));
  } catch (error) {
    console.error(error.message);
    process.exitCode = 1;
  }
}
