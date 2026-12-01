import React from 'react';
import {AbsoluteFill} from 'remotion';
import {FACES, POSES, Pose, Toon, mixPose} from './rig';
import {ASHA2, KABIR2} from './cast';
import {Bedroom, Cafe, CafeTable, Chair} from './env';

const sitPhone: Pose = {...POSES.sit, armR: {a: -8, b: 120}, handR: 'phone', tilt: 12, nod: 8, turn: 0.2, bodyTurn: 0.15};

/** Bedroom, evening. mood > 0: the room drains to blue-grey while Asha stays in colour (her inner state). */
export const BedroomScene: React.FC<{mood?: number}> = ({mood = 0}) => (
  <AbsoluteFill style={{background: '#000'}}>
    <svg width={1920} height={1080} viewBox="0 0 1920 1080">
      <defs><filter id="moodf"><feColorMatrix type="saturate" values={`${1 - 0.85 * mood}`} />
        <feColorMatrix type="matrix" values={`${1 - 0.35 * mood} 0 0 0 0  0 ${1 - 0.25 * mood} 0 0 0  0 0 ${1 + 0.05 * mood} 0 ${0.06 * mood}  0 0 0 1 0`} /></filter></defs>
      <g filter={mood ? 'url(#moodf)' : undefined}><Bedroom night={0.3} /></g>
      <g transform="translate(1130,800) scale(1.12)">
        <Toon d={ASHA2} pose={sitPhone} face={{...(mood ? FACES.worried : FACES.neutral), gaze: [-0.7, 0.7]}} />
      </g>
    </svg>
  </AbsoluteFill>
);

/** Café: Kabir telling a story with his hands, Asha laughing. */
export const sitSide = (dir: number): Partial<Pose> => ({legL: {a: 72 * dir, b: -72 * dir, abs: true}, legR: {a: 78 * dir, b: -74 * dir, abs: true}, thigh: 0.82});

export const CafeScene: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    <svg width={1920} height={1080} viewBox="0 0 1920 1080">
      <Cafe />
      <Chair x={640} y={900} /><Chair x={1300} y={900} flip />
      <g transform="translate(660,870) scale(1.1)"><Toon d={ASHA2} pose={{...POSES.sit, ...sitSide(1), turn: 0.55, bodyTurn: 0.45, tilt: -4, armL: {a: 14, b: 50}, armR: {a: 30, b: 120}, handR: 'hold'}} face={FACES.laugh} /></g>
      <g transform="translate(1280,860) scale(1.1)"><Toon d={KABIR2} pose={{...POSES.sit, ...sitSide(-1), turn: -0.55, bodyTurn: -0.45, tilt: 4, armL: {a: 62, b: -50}, handL: 'open', handLrot: 20, armR: {a: 16, b: 64}}} face={{...FACES.talk, brow: 0.35, browTilt: 0.15, open: 0.6, lower: 0.3, gaze: [-0.5, 0]}} /></g>
      <CafeTable x={960} y={890} />
    </svg>
  </AbsoluteFill>
);

/* ═══════════════ motion test: walk → sit → phone → mood; then a café conversation ═══════════════ */
import {useCurrentFrame, interpolate, Easing} from 'remotion';
import {FACES as F, mixFace, walkPose} from './rig';
import {blink as blinkAt} from '../lib/anim';

const ez = Easing.bezier(0.45, 0, 0.25, 1);
const k = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ez});

const BedroomMotion: React.FC<{t: number}> = ({t}) => {
  // 0–2.9 s walk in from the left; 2.9–3.5 turn; 3.5–4.1 sit; 4.2–4.7 phone up; 4.9 → mood
  const walkK = k(t, 0, 2.9);
  const x = interpolate(walkK, [0, 1], [180, 1130]);
  const standY = 742, sitY = 800;
  const walking = t < 2.9;
  const side: Pose = {...POSES.stand, turn: 0.8, bodyTurn: 0.7};
  let pose: Pose = walking ? walkPose(side, t * 0.95, 1) : side;
  const turnK = k(t, 2.9, 3.5);
  pose = mixPose(pose, {...POSES.stand, turn: 0.2, bodyTurn: 0.15}, turnK);
  pose = mixPose(pose, {...POSES.sit, turn: 0.2, bodyTurn: 0.15}, k(t, 3.5, 4.1));
  pose = mixPose(pose, sitPhone, k(t, 4.2, 4.75));
  const y = interpolate(k(t, 3.5, 4.1), [0, 1], [standY, sitY]);
  const mood = k(t, 4.9, 5.6);
  const face = mixFace(mixFace(F.neutral, {...F.neutral, gaze: [-0.7, 0.7]}, k(t, 4.4, 4.7)), {...F.worried, gaze: [-0.7, 0.7]}, k(t, 4.8, 5.2));
  return (
    <svg width={1920} height={1080} viewBox="0 0 1920 1080">
      <defs><filter id="moodf2"><feColorMatrix type="saturate" values={`${1 - 0.85 * mood}`} />
        <feColorMatrix type="matrix" values={`${1 - 0.35 * mood} 0 0 0 0  0 ${1 - 0.25 * mood} 0 0 0  0 0 ${1 + 0.05 * mood} 0 ${0.06 * mood}  0 0 0 1 0`} /></filter></defs>
      <g filter="url(#moodf2)"><Bedroom night={0.3} /></g>
      <g transform={`translate(${x},${y}) scale(1.12)`}>
        <Toon d={ASHA2} pose={pose} face={face} blink={blinkAt(t, 3)} breathe={Math.sin(t * 1.6) * 1.2} />
      </g>
    </svg>
  );
};

const CafeMotion: React.FC<{t: number}> = ({t}) => {
  // Kabir: three gestures in rhythm, talking; Asha: listens, nods, laughs (1.9 s), picks up her mug and sips (3.0–4.4 s)
  const g1: Pose = {...POSES.sit, ...sitSide(-1), turn: -0.55, bodyTurn: -0.45, tilt: 4, armL: {a: 62, b: -50}, handL: 'open', handLrot: 20, armR: {a: 16, b: 64}};
  const g2: Pose = {...g1, tilt: -3, armL: {a: 38, b: 40}, handL: 'point', armR: {a: 30, b: 90}, handR: 'open'};
  const g3: Pose = {...g1, tilt: 6, turn: -0.4, armL: {a: 85, b: -20}, handL: 'open', armR: {a: 60, b: -30}, handR: 'open'};
  const seq = [g1, g2, g3, g1, g2];
  const i = Math.min(seq.length - 2, Math.floor(t / 0.95));
  let kp = mixPose(seq[i], seq[i + 1], k(t - i * 0.95, 0.55, 0.95));
  if (t > 2.2) kp = mixPose(kp, {...g1, armL: {a: 20, b: 60}, handL: 'relaxed', tilt: 0}, k(t, 2.2, 2.7));     // he stops, smiles
  const talking = t < 2.3;
  const open = talking ? Math.max(0, Math.sin(t * 2 * Math.PI * 3.1) * Math.sin(t * 2 * Math.PI * 0.9 + 1)) * 0.8 : 0;
  const kFace = talking ? {...F.talk, brow: 0.35, browTilt: 0.15, open, lower: 0.25, gaze: [-0.5, 0] as [number, number]}
                        : mixFace({...F.happy, gaze: [-0.5, 0]}, {...F.laugh, gaze: [-0.5, 0]}, k(t, 2.4, 2.8));
  const aBase: Pose = {...POSES.sit, ...sitSide(1), turn: 0.55, bodyTurn: 0.45, tilt: -2, armL: {a: 14, b: 50}, armR: {a: 18, b: 70}, handR: 'relaxed'};
  let ap = mixPose(aBase, {...aBase, tilt: -8, nod: -4, lean: -4}, k(t, 1.9, 2.2));                               // laugh: head back
  ap = mixPose(ap, {...aBase, armR: {a: 34, b: 30}, handR: 'hold'}, k(t, 3.0, 3.4));                              // reach for mug
  ap = mixPose(ap, {...aBase, armR: {a: 30, b: 128}, handR: 'hold', tilt: 6, nod: 4}, k(t, 3.5, 4.0));            // lift and sip
  const nod = t < 1.8 ? Math.sin(t * 5) * 2 : 0;
  ap = {...ap, nod: (ap.nod ?? 0) + nod};
  const aFace = t < 1.9 ? {...F.happy, gaze: [0.5, 0] as [number, number]} : t < 3.0 ? mixFace(F.happy, F.laugh, k(t, 1.9, 2.1)) : mixFace(F.laugh, {...F.happy, lid: 0.5}, k(t, 3.0, 3.5));
  const mugOnTable = t < 3.35;
  const cam = 1 + 0.12 * k(t, 0, 5);
  return (
    <svg width={1920} height={1080} viewBox="0 0 1920 1080">
      <g transform={`translate(960,640) scale(${cam}) translate(-960,-640)`}>
        <Cafe />
        <Chair x={640} y={900} /><Chair x={1300} y={900} flip />
        <g transform="translate(660,870) scale(1.1)"><Toon d={ASHA2} pose={ap} face={aFace} blink={blinkAt(t, 5)} /></g>
        <g transform="translate(1280,860) scale(1.1)"><Toon d={KABIR2} pose={kp} face={kFace} blink={blinkAt(t + 1, 9)} /></g>
        <CafeTable x={960} y={890} />
        {!mugOnTable && <g transform={`translate(${interpolate(k(t, 3.35, 4.0), [0, 1], [800, 765])},${interpolate(k(t, 3.35, 4.0), [0, 1], [830, 760])})`}>
          <rect x={-26} y={-44} width={52} height={50} rx={7} fill="#F3E9D7" stroke="#2A1F1B" strokeWidth={3.4} /></g>}
        {!mugOnTable && <rect x={784} y={814} width={56} height={54} fill="#D9B98A" />}
      </g>
    </svg>
  );
};

export const MotionTest: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / 30;
  const x = k(t, 5.6, 6.1);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {x < 1 && <AbsoluteFill><BedroomMotion t={t} /></AbsoluteFill>}
      {x > 0 && <AbsoluteFill style={{opacity: x}}><CafeMotion t={t - 5.6} /></AbsoluteFill>}
    </AbsoluteFill>
  );
};
