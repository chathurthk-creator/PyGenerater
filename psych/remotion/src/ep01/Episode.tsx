/**
 * Illustrated episode renderer: layered static illustrations + cinematic camera (Ken Burns, gentle parallax),
 * transitions, replay effect, research lower-thirds, diagrams, title card and subtitles.
 * Driven entirely by a JSON shot list (public/ep01/review.json or full.json) produced by the episode build scripts.
 */
import React from 'react';
import {AbsoluteFill, Easing, Img, interpolate, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {FONT} from '../brand';

export type Cam = {s: number; x: number; y: number};
export type Shot = {img: string; start: number; end: number; from: Cam | null; to: Cam | null; fx: string | null;
  lower: [string, string] | null; text: string | null; in: string; layers: string[]};
export type EpData = {fps: number; duration: number; shots: Shot[]; subs: [number, number, string][]; estimated?: boolean; tag?: string};

const CW = 2880, CH = 1620, FW = 1920, FH = 1080;
const PAR: Record<string, number> = {bg: 0.9, ch: 1, fg: 1.12};
const XF = 0.7;                       // dissolve length (s)
const ease = Easing.inOut(Easing.sin);

const Layered: React.FC<{shot: Shot; t: number}> = ({shot, t}) => {
  const c0 = shot.from!, c1 = shot.to!;
  const p = ease(Math.min(1, Math.max(0, t)));
  const s = c0.s + (c1.s - c0.s) * p, fx = c0.x + (c1.x - c0.x) * p, fy = c0.y + (c1.y - c0.y) * p;
  return <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
    {shot.layers.map(k => {
      const z = (FW / CW) * (1 + (s - 1) * PAR[k]);
      // keep the focus point centred, but never show beyond the canvas edge
      let tx = FW / 2 - fx * CW * z, ty = FH / 2 - fy * CH * z;
      tx = Math.min(0, Math.max(FW - CW * z, tx)); ty = Math.min(0, Math.max(FH - CH * z, ty));
      return <Img key={k} src={staticFile(`ep01/${shot.img}/${k}.png`)}
                  style={{position: 'absolute', left: 0, top: 0, width: CW, height: CH, transformOrigin: '0 0', transform: `translate(${tx}px,${ty}px) scale(${z})`}} />;
    })}
  </AbsoluteFill>;
};

const ReplayFX: React.FC<{f: number; dur: number; dark: number}> = ({f, dur, dark}) => {
  const pos = 1 - ((f % 45) / 45);                      // the scrub head keeps rewinding
  const jolt = f % 45 < 3 ? 1 : 0;
  return <AbsoluteFill>
    <AbsoluteFill style={{background: `rgba(10,12,20,${0.18 + dark * 0.25})`, mixBlendMode: 'multiply'}} />
    <AbsoluteFill style={{border: '26px solid #0B0C10', boxShadow: 'inset 0 0 120px rgba(0,0,0,.75)'}} />
    {[0, 1].map(i => <div key={i} style={{position: 'absolute', left: 0, right: 0, top: i ? undefined : 0, bottom: i ? 0 : undefined, height: 26, display: 'flex', gap: 28, paddingLeft: 20, alignItems: 'center'}}>
      {Array.from({length: 40}).map((_, j) => <div key={j} style={{width: 18, height: 12, borderRadius: 3, background: '#2A2C34'}} />)}</div>)}
    <div style={{position: 'absolute', left: 120, right: 120, top: 74, height: 8, borderRadius: 4, background: 'rgba(255,255,255,.25)'}}>
      <div style={{width: `${pos * 100}%`, height: '100%', borderRadius: 4, background: '#E2574C'}} />
      <div style={{position: 'absolute', left: `calc(${pos * 100}% - 12px)`, top: -8, width: 24, height: 24, borderRadius: 12, background: '#F2EBE0'}} /></div>
    <div style={{position: 'absolute', left: 120, top: 96, fontFamily: FONT, fontWeight: 700, fontSize: 30, color: '#F2EBE0', letterSpacing: 3, opacity: .85}}>◀◀ REPLAY</div>
    {jolt ? <AbsoluteFill style={{background: 'rgba(255,255,255,.10)'}} /> : null}
  </AbsoluteFill>;
};

const Lower: React.FC<{f: number; a: string; b: string}> = ({f, a, b}) => {
  const o = interpolate(f, [12, 30, 330, 350], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const x = interpolate(f, [12, 34], [-40, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  return <div style={{position: 'absolute', left: 90, top: 80, opacity: o, transform: `translateX(${x}px)`, fontFamily: FONT}}>
    <div style={{display: 'flex', alignItems: 'stretch', gap: 18}}>
      <div style={{width: 6, background: '#5FA8D3', borderRadius: 3}} />
      <div style={{background: 'rgba(14,16,24,.72)', padding: '14px 24px', borderRadius: 10}}>
        <div style={{fontWeight: 700, fontSize: 34, color: '#F2EBE0'}}>{a}</div>
        <div style={{fontWeight: 500, fontSize: 26, color: '#BFD3E6', marginTop: 4}}>{b}</div></div></div></div>;
};

const Quote: React.FC<{f: number; text: string}> = ({f, text}) => {
  const o = interpolate(f, [6, 20], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return <div style={{position: 'absolute', left: 0, right: 0, top: 70, textAlign: 'center', opacity: o, fontFamily: FONT, fontStyle: 'italic', fontWeight: 600, fontSize: 46, color: '#FFF4E0', textShadow: '0 3px 14px rgba(0,0,0,.8)'}}>{text}</div>;
};

const Title: React.FC<{f: number}> = ({f}) => {
  const o1 = interpolate(f, [20, 50], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const o2 = interpolate(f, [55, 85], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const o3 = interpolate(f, [90, 120], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const y = interpolate(f, [20, 60], [20, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  return <AbsoluteFill style={{justifyContent: 'center', paddingLeft: 150, fontFamily: FONT}}>
    <div style={{opacity: o3, fontSize: 28, fontWeight: 600, letterSpacing: 6, color: '#BFD3E6', marginBottom: 26}}>CS VAULT · INSIDE THE QUIET MIND</div>
    <div style={{opacity: o1, transform: `translateY(${y}px)`, fontSize: 92, fontWeight: 700, color: '#F7EEDC', lineHeight: 1.05, maxWidth: 1100}}>Why You Replay Conversations</div>
    <div style={{opacity: o2, fontSize: 40, fontWeight: 500, color: '#E8D8BC', marginTop: 24, maxWidth: 1000}}>…and what the other person actually remembers</div>
  </AbsoluteFill>;
};

const Timeline: React.FC<{f: number}> = ({f}) => {
  const grow = interpolate(f, [10, 70], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const hi = interpolate(f, [80, 110], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const zoom = interpolate(f, [100, 420], [1, 1.14], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  const L = 1500, x0 = 210, X = x0 + L * 0.63;
  return <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, #2A2238 0%, #12101A 70%)', fontFamily: FONT}}>
    <AbsoluteFill style={{transform: `scale(${zoom})`, transformOrigin: `${X}px 540px`}}>
      <div style={{position: 'absolute', left: x0, top: 520, width: L * grow, height: 26, borderRadius: 13, background: 'linear-gradient(90deg,#E8A458,#F0C27A)'}} />
      {Array.from({length: 13}).map((_, i) => <div key={i} style={{position: 'absolute', left: x0 + i * L / 12, top: 556, width: 3, height: i % 4 === 0 ? 30 : 16, background: '#8A7A6A', opacity: grow}} />)}
      {['0 h', '1 h', '2 h', '3 h'].map((s, i) => <div key={s} style={{position: 'absolute', left: x0 + i * L / 3 - 40, top: 596, width: 80, textAlign: 'center', color: '#BBA88E', fontSize: 26, opacity: grow}}>{s}</div>)}
      <div style={{position: 'absolute', left: X - 4, top: 488, width: 8, height: 90, borderRadius: 4, background: '#E2574C', opacity: hi, boxShadow: `0 0 ${30 * hi}px #E2574C`}} />
      <div style={{position: 'absolute', left: x0, top: 420, color: '#F0D8B0', fontSize: 40, fontWeight: 600, opacity: grow}}>3 hours</div>
      <div style={{position: 'absolute', left: X - 160, top: 650, width: 320, textAlign: 'center', color: '#F2A39A', fontSize: 40, fontWeight: 700, opacity: hi}}>3 seconds</div>
    </AbsoluteFill></AbsoluteFill>;
};

const Subs: React.FC<{subs: EpData['subs']; t: number}> = ({subs, t}) => {
  const cur = subs.find(([a, b]) => t >= a && t <= b + 0.15);
  if (!cur) return null;
  return <div style={{position: 'absolute', left: 160, right: 160, bottom: 70, textAlign: 'center'}}>
    <span style={{fontFamily: FONT, fontWeight: 600, fontSize: 46, lineHeight: 1.3, color: '#FFFFFF', background: 'rgba(8,9,14,.55)', padding: '6px 22px', borderRadius: 12,
                  boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone', textShadow: '0 2px 6px rgba(0,0,0,.6)'}}>{cur[2]}</span></div>;
};

export const Episode: React.FC<{data: EpData; subs?: boolean}> = ({data, subs = true}) => {
  const frame = useCurrentFrame(), fps = data.fps, t = frame / fps;
  return <AbsoluteFill style={{background: '#000'}}>
    {data.shots.map((sh, i) => {
      const a = Math.round(sh.start * fps), b = Math.round(sh.end * fps);
      const nxt = data.shots[i + 1];
      const tail = nxt && (nxt.in === 'dissolve' || nxt.in === 'fade') ? Math.round(XF * fps) : 0;
      return <Sequence key={i} from={a} durationInFrames={b - a + tail}>
        <ShotView shot={sh} len={b - a + tail} fps={fps} />
      </Sequence>;
    })}
    <AbsoluteFill style={{boxShadow: 'inset 0 0 260px rgba(0,0,0,.45)', pointerEvents: 'none'}} />
    {subs && <Subs subs={data.subs} t={t} />}
    {(data.estimated || data.tag) && <div style={{position: 'absolute', right: 30, top: 24, fontFamily: FONT, fontSize: 20, color: 'rgba(255,255,255,.55)'}}>{data.tag ?? 'REVIEW · timing estimated · narration pending'}</div>}
  </AbsoluteFill>;
};

const ShotView: React.FC<{shot: Shot; len: number; fps: number}> = ({shot, len, fps}) => {
  const f = useCurrentFrame();
  const fadeIn = shot.in === 'dissolve' || shot.in === 'fade' ? interpolate(f, [0, XF * fps], [0, 1], {extrapolateRight: 'clamp'}) : 1;
  const flash = shot.in === 'replay' ? interpolate(f, [0, 8], [0.85, 0], {extrapolateRight: 'clamp'}) : 0;
  const t = f / Math.max(1, len - 1);
  const grade = shot.fx === 'replay' ? 'grayscale(.65) contrast(1.05) brightness(.9)' : shot.fx === 'replay2' ? 'grayscale(.8) contrast(1.1) brightness(.75)'
    : shot.fx === 'darken' ? `brightness(${1 - 0.35 * t}) saturate(${1 - 0.4 * t})` : 'none';
  return <AbsoluteFill style={{opacity: fadeIn}}>
    <AbsoluteFill style={{filter: grade}}>
      {shot.img === 'TIMELINE' ? <Timeline f={f} /> : <Layered shot={shot} t={t} />}
    </AbsoluteFill>
    {(shot.fx?.startsWith('replay') || shot.fx === 'rewind') && <ReplayFX f={f} dur={len} dark={shot.fx === 'replay2' ? 1 : 0} />}
    {shot.text === 'TITLE' ? <Title f={f} /> : shot.text ? <Quote f={f} text={shot.text} /> : null}
    {shot.lower && <Lower f={f} a={shot.lower[0]} b={shot.lower[1]} />}
    {flash > 0 && <AbsoluteFill style={{background: `rgba(255,255,255,${flash})`}} />}
  </AbsoluteFill>;
};
