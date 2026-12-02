import React from 'react';
import {AbsoluteFill} from 'remotion';
import {ASHA, KABIR, EX, Mode, PP, Pro, ProDefs, ProHead} from './pro';
export const ProDebug: React.FC<{mode: Mode}> = ({mode}) => (
  <AbsoluteFill style={{background: '#F2EBE0'}}>
    <svg width={1920} height={1080} viewBox="0 0 1920 1080"><ProDefs />
      {(['front', 'q', 'side'] as const).map((v, i) => <g key={v} transform={`translate(${200 + i * 330},300) scale(2.6)`}><ProHead c={ASHA} v={v} e={EX.neutral} mode={mode} uid={`d${i}`} /></g>)}
      {(['front', 'q', 'side'] as const).map((v, i) => <g key={v} transform={`translate(${200 + i * 330},780) scale(2.6)`}><ProHead c={KABIR} v={v} e={EX.happy} mode={mode} uid={`k${i}`} /></g>)}
      <g transform="translate(1300,1000) scale(1.45)"><Pro c={ASHA} pose={PP.front} e={EX.neutral} mode={mode} uid="b1" /></g>
      <g transform="translate(1680,1000) scale(1.35)"><Pro c={KABIR} pose={PP.q} e={EX.happy} mode={mode} uid="b2" /></g>
    </svg></AbsoluteFill>);
