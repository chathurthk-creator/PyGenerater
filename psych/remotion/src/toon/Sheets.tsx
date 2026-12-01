import React from 'react';
import {AbsoluteFill} from 'remotion';
import {FONT} from '../brand';
import {Design, FACES, Hand, HeadV2, POSES, Toon} from './rig';
import {ASHA2, KABIR2} from './cast';

const BG = '#F3EBDD';
const label = (x: number, y: number, s: string, size = 22) =>
  <text x={x} y={y} textAnchor="middle" fontFamily={FONT} fontWeight={500} fontSize={size} fill="#4A4038">{s}</text>;

export const DesignSheet: React.FC<{who: 'asha' | 'kabir'}> = ({who}) => {
  const d: Design = who === 'asha' ? ASHA2 : KABIR2;
  const faces = ['neutral', 'happy', 'laugh', 'talk', 'worried', 'embarrassed', 'sad', 'surprised', 'thinking'];
  return (
    <AbsoluteFill style={{background: BG}}>
      <svg width={1920} height={1080} viewBox="0 0 1920 1080">
        <text x={70} y={92} fontFamily={FONT} fontWeight={600} fontSize={56} fill="#2A1F1B">{who === 'asha' ? 'Asha' : 'Kabir'}</text>
        <text x={70} y={134} fontFamily={FONT} fontWeight={500} fontSize={24} fill="#6A5E54">
          {who === 'asha' ? 'About 30 · calm, observant, a little self-critical · the one who replays things'
                          : 'About 32 · warm, easy laugh, talks with his hands · the other side of the conversation'}</text>
        {([[0, 'Front', false], [0.55, '¾ view', false], [-0.55, '¾ (other side)', false], [0, 'Back', true]] as [number, string, boolean][]).map(([turn, name, back], i) => (
          <g key={i} transform={`translate(${150 + i * 200},${640}) scale(0.72)`}>
            <Toon d={d} pose={{...POSES.stand, turn, bodyTurn: turn * 0.8, back}} face={FACES.neutral} />
            <g transform="scale(1.39)">{label(0, 380, name, 22)}</g>
          </g>))}
        <line x1={890} y1={190} x2={890} y2={1010} stroke="#D6CBB8" strokeWidth={2} />
        {faces.map((f, i) => (
          <g key={f} transform={`translate(${1060 + (i % 3) * 290},${300 + Math.floor(i / 3) * 270}) scale(1.15)`}>
            <HeadV2 d={d} face={FACES[f]} turn={0.3} blink={0} />
            <g transform="scale(0.87)">{label(0, 135, f[0].toUpperCase() + f.slice(1))}</g>
          </g>))}
        <text x={70} y={1050} fontFamily={FONT} fontWeight={500} fontSize={18} fill="#8A7E72">CS VAULT · Inside the Quiet Mind · character design v2 (outlined toon rig) · original design</text>
      </svg>
    </AbsoluteFill>
  );
};

export const PoseSheet: React.FC = () => {
  const poses: [keyof typeof POSES, string, keyof typeof FACES][] = [
    ['wave', 'Wave', 'happy'], ['think', 'Thinking', 'thinking'], ['phone', 'On the phone', 'worried'],
    ['shrug', 'Shrug', 'neutral'], ['facepalm', 'Cringe', 'embarrassed'], ['explain', 'Explaining', 'talk']];
  return (
    <AbsoluteFill style={{background: BG}}>
      <svg width={1920} height={1080} viewBox="0 0 1920 1080">
        <text x={70} y={92} fontFamily={FONT} fontWeight={600} fontSize={48} fill="#2A1F1B">Reusable poses</text>
        <text x={70} y={130} fontFamily={FONT} fontWeight={500} fontSize={22} fill="#6A5E54">Each pose is a set of joint angles: any two can be blended, so gestures, walking and sitting animate smoothly.</text>
        {poses.map(([p, name, f], i) => (
          <g key={p}>
            <g transform={`translate(${170 + i * 300},${560}) scale(0.62)`}><Toon d={ASHA2} pose={POSES[p]} face={FACES[f]} /></g>
            <g transform={`translate(${170 + i * 300},${930}) scale(0.6)`}><Toon d={KABIR2} pose={{...POSES[p]}} face={FACES[f === 'worried' ? 'neutral' : f]} /></g>
            {label(170 + i * 300, 1050, name)}
          </g>))}
      </svg>
    </AbsoluteFill>
  );
};

export const HandSheet: React.FC = () => {
  const kinds = ['relaxed', 'open', 'wave', 'point', 'fist', 'hold', 'chin', 'thumbsup', 'phone'] as const;
  return (
    <AbsoluteFill style={{background: BG}}>
      <svg width={1920} height={1080} viewBox="0 0 1920 1080">
        <text x={70} y={92} fontFamily={FONT} fontWeight={600} fontSize={48} fill="#2A1F1B">Hand library</text>
        <text x={70} y={130} fontFamily={FONT} fontWeight={500} fontSize={22} fill="#6A5E54">Nine reusable hand shapes, mirrored for either hand, coloured per character.</text>
        {kinds.map((k, i) => (
          <g key={k}>
            <g transform={`translate(${170 + i * 195},${330}) scale(2.4) rotate(180)`}><Hand kind={k} skin={ASHA2.skin} shade={ASHA2.skinShade} /></g>
            <g transform={`translate(${170 + i * 195},${700}) scale(2.4) rotate(180)`}><Hand kind={k} skin={KABIR2.skin} shade={KABIR2.skinShade} flip /></g>
            {label(170 + i * 195, 900, k)}
          </g>))}
      </svg>
    </AbsoluteFill>
  );
};
