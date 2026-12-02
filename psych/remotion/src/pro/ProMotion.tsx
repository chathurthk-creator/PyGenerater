import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {FONT} from '../brand';
import {ASHA, EX, KABIR, Mode, Mouth, ProDefs, ProPose, Pro} from './pro';

/** Procedural walk: every angle is a sine of the cycle phase, so any length of walk is free. */
const walk = (t: number, bounce: number): ProPose => {
  const p = t * Math.PI * 2, s = Math.sin(p), c = Math.cos(p);
  const knee = (ph: number) => Math.max(0, Math.sin(ph)) * 48;
  return {view: 'side', lean: 3, y: -Math.abs(Math.cos(p)) * bounce,
    legL: [-24 * s, -24 * s - knee(p + Math.PI * 0.1)], legR: [24 * s, 24 * s - knee(p + Math.PI * 1.1)],
    armL: [22 * s, 22 * s + 18 + 8 * c], armR: [-22 * s, -22 * s + 18 - 8 * c], handL: 'fist', handR: 'fist'};
};
const talkMouth = (f: number): Mouth => (['talkA', 'talkE', 'closed', 'talkO', 'talkA', 'talkE', 'closed', 'closed'] as Mouth[])[Math.floor(f / 4) % 8];

const Half: React.FC<{mode: Mode; x: number; f: number}> = ({mode, x, f}) => {
  const blink = [40, 41, 42, 120, 121, 122].includes(f) ? 1 : 0;
  const g = Math.sin(f / 14);
  const talking = Math.floor(f / 45) % 2 === 0;
  const asha: ProPose = {view: 'q', tilt: -3 + g * 2, armL: [10 + g * 6, 100 + g * 18], armR: [5, 10], legL: [4, 2], legR: [-6, -2], handL: 'open', handLrot: g * 10};
  const kx = ((f * 3.2) % 700) - 120;
  return (
    <g transform={`translate(${x},0)`} clipPath={`url(#half${mode})`}><clipPath id={`half${mode}`}><rect x={0} y={0} width={960} height={1080} /></clipPath>
      <rect x={0} y={0} width={960} height={1080} fill={mode === 'A' ? '#EFE6D8' : '#F3ECE1'} />
      <rect x={0} y={866} width={960} height={214} fill={mode === 'A' ? '#D9CBB6' : '#DDD0BC'} />
      <g transform={`translate(${kx},655) scale(0.82)`}><Pro c={KABIR} pose={walk(f / 26, 8)} e={EX.happy} mode={mode} uid={`w${mode}`} blink={blink} /></g>
      <g transform="translate(700,650) scale(0.84)"><Pro c={ASHA} pose={asha} e={{...(talking ? EX.talk : EX.happy), mouth: talking ? talkMouth(f) : 'smile'}} mode={mode} uid={`t${mode}`} blink={blink} breathe={Math.sin(f / 20) * 2} /></g>
      <text x={40} y={70} fontFamily={FONT} fontWeight={600} fontSize={34} fill="#2A1F1B">{mode === 'A' ? 'Option A · polished dimensional' : 'Option B · illustrated 2D'}</text>
    </g>
  );
};
export const ProMotion: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill><svg width={1920} height={1080} viewBox="0 0 1920 1080"><ProDefs /><Half mode="A" x={0} f={f} /><Half mode="B" x={960} f={f} />
    <line x1={960} y1={0} x2={960} y2={1080} stroke="#BFB2A0" strokeWidth={3} /></svg></AbsoluteFill>;
};
