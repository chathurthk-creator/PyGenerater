import React from 'react';
import {AbsoluteFill, staticFile} from 'remotion';
import {C, FONT} from '../brand';
import {EXPR} from '../characters/Head';
import {AshaHead, KabirHead, OUTFIT, Torso} from '../characters/Cast';
import {Paper} from '../fx/Fx';

const names: [string, string][] = [['neutral', 'Neutral'], ['soft', 'Soft smile'], ['worry', 'Worry'], ['cringe', 'Cringe'],
  ['smile', 'Smile'], ['laugh', 'Laugh'], ['cold', 'Imagined: cold']];

export const CharacterSheet: React.FC<{who: 'asha' | 'kabir'}> = ({who}) => {
  const H = who === 'asha' ? AshaHead : KabirHead;
  const o = who === 'asha' ? OUTFIT.ashaCafe : OUTFIT.kabirCafe;
  const list = who === 'asha' ? names.filter(n => n[0] !== 'laugh') : names.filter(n => n[0] !== 'cringe');
  return (
    <AbsoluteFill style={{background: C.paper}}>
      <Paper opacity={0.5} />
      <svg width={1920} height={1080} viewBox="0 0 1920 1080">
        <text x={80} y={110} fontFamily={FONT} fontSize={54} fill={C.ink}>{who === 'asha' ? 'Asha' : 'Kabir'}</text>
        <text x={80} y={160} fontFamily={FONT} fontSize={26} fill={C.slate}>
          {who === 'asha' ? 'About 30 · calm, observant · the one who replays it' : 'About 32 · warm, easy laugh · the other side of the conversation'}
        </text>
        <g transform="translate(330,640) scale(2.6)">
          <Torso o={o} breath={0} />
          <H uid="hero" e={EXPR.neutral} blink={0} light="right" shade={0.35} />
        </g>
        {list.map(([k, label], i) => (
          <g key={k} transform={`translate(${830 + (i % 3) * 360},${300 + Math.floor(i / 3) * 330})`}>
            <g transform="scale(1.9)"><H uid={`x${i}`} e={EXPR[k]} blink={0} light="right" shade={0.3} /></g>
            <text x={0} y={175} textAnchor="middle" fontFamily={FONT} fontSize={24} fill={C.slate}>{label}</text>
          </g>
        ))}
        <text x={80} y={1030} fontFamily={FONT} fontSize={20} fill={C.slate}>CS VAULT · Inside the Quiet Mind · character study v0.1 (prototype)</text>
      </svg>
    </AbsoluteFill>
  );
};
