import React from 'react';
import {AbsoluteFill} from 'remotion';
import {FONT} from '../brand';
import {ASHA, Char, EX, KABIR, Mode, Mouth, PP, Pro, ProDefs, ProHead} from './pro';

const BG = '#F2EBE0';
const T = (x: number, y: number, s: string, size = 20, w = 500, fill = '#4A3F36') =>
  <text x={x} y={y} textAnchor="middle" fontFamily={FONT} fontWeight={w} fontSize={size} fill={fill}>{s}</text>;
const Title: React.FC<{t: string; sub: string}> = ({t, sub}) => <g>
  <text x={50} y={68} fontFamily={FONT} fontWeight={600} fontSize={44} fill="#2A1F1B">{t}</text>
  <text x={50} y={102} fontFamily={FONT} fontWeight={500} fontSize={21} fill="#7A6D60">{sub}</text>
  <text x={1870} y={1060} textAnchor="end" fontFamily={FONT} fontWeight={500} fontSize={16} fill="#9A8D80">CS VAULT · Inside the Quiet Mind · character design v3 · original</text>
</g>;
const modeName = (m: Mode) => m === 'A' ? 'Option A · polished dimensional' : 'Option B · illustrated 2D';
const Stool = () => <g><rect x={-70} y={2} width={140} height={22} rx={8} fill="#8A5B3C" /><rect x={-56} y={24} width={12} height={118} fill="#6A4430" /><rect x={44} y={24} width={12} height={118} fill="#6A4430" /></g>;

/** Turnaround + poses, one character, one finish */
export const ProSheet: React.FC<{who: 'asha' | 'kabir'; mode: Mode}> = ({who, mode}) => {
  const c: Char = who === 'asha' ? ASHA : KABIR;
  const bodies: [string, keyof typeof PP, keyof typeof EX][] = [['Front', 'front', 'neutral'], ['¾ view', 'q', 'happy'], ['Side', 'side', 'neutral'],
    ['Back', 'back', 'neutral'], ['Walk · contact', 'walkContact', 'neutral'], ['Walk · passing', 'walkPass', 'happy'],
    [who === 'asha' ? 'Thinking' : 'Talking', who === 'asha' ? 'think' : 'explain', who === 'asha' ? 'thinking' : 'talk'], ['Sitting', 'sit', 'happy']];
  const sc = who === 'asha' ? 0.98 : 0.93;
  return (
    <AbsoluteFill style={{background: BG}}>
      <svg width={1920} height={1080} viewBox="0 0 1920 1080">
        <ProDefs />
        <Title t={who === 'asha' ? 'Asha' : 'Kabir'} sub={(who === 'asha' ? 'About 30 · calm, observant · mustard kurti, low side braid, gold hoops and bangle' : 'About 32 · friendly, expressive · rolled denim shirt, trimmed beard, short wavy hair') + '   ·   ' + modeName(mode)} />
        <line x1={50} y1={930} x2={1870} y2={930} stroke="#D8CCBA" strokeWidth={2} />
        {bodies.map(([label, p, e], i) => (
          <g key={p}>
            <g transform={`translate(${150 + i * 230},${p === 'sit' ? 790 : 660}) scale(${sc})`}>
              {p === 'sit' && <Stool />}
              <Pro c={c} pose={PP[p]} e={EX[e]} mode={mode} uid={`${who}-${p}`} />
            </g>
            {T(150 + i * 230, 990, label)}
          </g>))}
      </svg>
    </AbsoluteFill>
  );
};

/** Expressions, both characters, one finish */
export const ProFaces: React.FC<{mode: Mode}> = ({mode}) => {
  const rows: [Char, string[]][] = [
    [ASHA, ['neutral', 'happy', 'laugh', 'worried', 'embarrassed', 'confused', 'thinking', 'surprised']],
    [KABIR, ['neutral', 'happy', 'laugh', 'concern', 'surprised', 'thinking', 'confused', 'talk']]];
  return (
    <AbsoluteFill style={{background: BG}}>
      <svg width={1920} height={1080} viewBox="0 0 1920 1080">
        <ProDefs />
        <Title t="Expressions" sub={`Asha and Kabir · same face rig, 8 expressions each (any can be blended and animated) · ${modeName(mode)}`} />
        {rows.map(([c, ex], r) => ex.map((e, i) => (
          <g key={`${r}-${e}`}>
            <g transform={`translate(${160 + i * 228},${330 + r * 420}) scale(1.75)`}>
              <ProHead c={c} v={i % 4 === 3 ? 'q' : 'front'} e={EX[e]} mode={mode} uid={`f${r}${i}`} />
            </g>
            {T(160 + i * 228, 470 + r * 420, e[0].toUpperCase() + e.slice(1))}
          </g>)))}
      </svg>
    </AbsoluteFill>
  );
};

/** Construction sheet: head turnaround, mouth set for lip sync, hands, exploded arm and leg parts */
export const ProParts: React.FC<{mode: Mode}> = ({mode}) => {
  const mouths: [Mouth, string][] = [['closed', 'M B P'], ['talkE', 'E I'], ['talkA', 'A'], ['talkO', 'O U'], ['o', 'oo / wow'], ['smile', 'smile'], ['frown', 'frown'], ['cringe', 'cringe']];
  const hands = ['relaxed', 'open', 'point', 'fist', 'hold', 'wave', 'chin', 'phone'] as const;
  const views = ['front', 'q', 'side', 'back'] as const;
  return (
    <AbsoluteFill style={{background: BG}}>
      <svg width={1920} height={1080} viewBox="0 0 1920 1080">
        <ProDefs />
        <Title t="Construction kit" sub={`Reusable parts for the animation rig · ${modeName(mode)}`} />
        {T(330, 160, 'Head turnaround', 22, 600)}
        {views.map((v, i) => <g key={v}>
          <g transform={`translate(${110 + i * 150},${280}) scale(1.05)`}><ProHead c={ASHA} v={v} e={EX.neutral} mode={mode} uid={`pa${i}`} /></g>
          <g transform={`translate(${110 + i * 150},${490}) scale(1.05)`}><ProHead c={KABIR} v={v} e={EX.neutral} mode={mode} uid={`pk${i}`} /></g>
        </g>)}
        {T(1250, 160, 'Mouth set (lip sync from the voice track)', 22, 600)}
        {mouths.map(([m, l], i) => <g key={m}>
          <clipPath id={`mc${i}`}><circle cx={790 + i * 132} cy={258} r={54} /></clipPath>
          <circle cx={790 + i * 132} cy={258} r={56} fill="#E8DDCC" />
          <g clipPath={`url(#mc${i})`}><g transform={`translate(${790 + i * 132},${258}) scale(3) translate(0,-24)`}><ProHead c={i % 2 ? KABIR : ASHA} v="front" e={{...EX.neutral, mouth: m}} mode={mode} uid={`m${i}`} /></g></g>
          {T(790 + i * 132, 345, l, 17)}
        </g>)}
        {T(1250, 400, 'Hand library (either hand, both skin tones)', 22, 600)}
        {hands.map((h, i) => <g key={h}>
          <g transform={`translate(${790 + i * 132},${440}) scale(1.4)`}>
            <Pro c={i % 2 ? KABIR : ASHA} pose={{view: 'front', armL: [0, 0], armR: [0, 0], legL: [0, 0], legR: [0, 0]}} e={EX.neutral} mode={mode} uid="x" handOnly={h} />
          </g>
          {T(790 + i * 132, 590, h, 17)}
        </g>)}
        {T(960, 650, 'Body parts: each joint is a pivot (shoulder, elbow, wrist, hip, knee, ankle, neck)', 22, 600)}
        <g transform="translate(330,880) scale(0.5)"><Pro c={ASHA} pose={PP.front} e={EX.neutral} mode={mode} uid="ex1" explode /></g>
        <g transform="translate(980,880) scale(0.5)"><Pro c={KABIR} pose={PP.explain} e={EX.talk} mode={mode} uid="ex2" /></g>
        <g transform="translate(1560,880) scale(0.5)"><Pro c={KABIR} pose={PP.front} e={EX.neutral} mode={mode} uid="ex3" explode /></g>
      </svg>
    </AbsoluteFill>
  );
};
