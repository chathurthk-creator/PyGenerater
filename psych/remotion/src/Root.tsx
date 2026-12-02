import React from 'react';
import {Composition, Still, staticFile} from 'remotion';
import {CharacterSheet} from './scenes/CharacterSheet';
import {TheReplay} from './scenes/Replay';
import tl from '../public/the-replay/timeline.json';
import {FONT} from './brand';
import {DesignSheet, HandSheet, PoseSheet} from './toon/Sheets';
import {BedroomScene, CafeScene, MotionTest} from './toon/Scenes';
import {ProFaces, ProParts, ProSheet} from './pro/ProSheet';
import {Episode, EpData} from './ep01/Episode';
import ep01review from '../public/ep01/review.json';
import ep01s1 from '../public/ep01/section1.json';
import {ProDebug} from './pro/ProDebug';
import {ProMotion} from './pro/ProMotion';

const fontCss = `
@font-face { font-family: ${FONT}; src: url(${staticFile('fonts/Inter-Medium.otf')}) format('opentype'); font-weight: 500; }
@font-face { font-family: ${FONT}; src: url(${staticFile('fonts/InterDisplay-SemiBold.otf')}) format('opentype'); font-weight: 600; }
@font-face { font-family: ${FONT}; src: url(${staticFile('fonts/InterDisplay-Light.otf')}) format('opentype'); font-weight: 300; }`;
export const Fonts: React.FC = () => <style>{fontCss}</style>;

export const Root: React.FC = () => (
  <>
    <Composition id="TheReplay" component={() => <><Fonts /><TheReplay /></>} durationInFrames={Math.round(tl.duration * 30)} fps={30} width={1920} height={1080} />
    <Still id="V2Asha" component={() => <><Fonts /><DesignSheet who="asha" /></>} width={1920} height={1080} />
    <Still id="V2Kabir" component={() => <><Fonts /><DesignSheet who="kabir" /></>} width={1920} height={1080} />
    <Still id="V2Hands" component={() => <><Fonts /><HandSheet /></>} width={1920} height={1080} />
    <Composition id="V2Motion" component={MotionTest} durationInFrames={330} fps={30} width={1920} height={1080} />
    <Still id="V3DebugA" component={() => <><Fonts /><ProDebug mode="A" /></>} width={1920} height={1080} />
    <Still id="V3DebugB" component={() => <><Fonts /><ProDebug mode="B" /></>} width={1920} height={1080} />
    <Composition id="Ep01Section1" component={() => <><Fonts /><Episode data={ep01s1 as unknown as EpData} /></>} durationInFrames={Math.round((ep01s1 as any).duration * 30)} fps={30} width={1920} height={1080} />
    <Composition id="Ep01Review" component={() => <><Fonts /><Episode data={ep01review as unknown as EpData} /></>} durationInFrames={Math.round((ep01review as any).duration * 30)} fps={30} width={1920} height={1080} />
    <Composition id="V3Motion" component={() => <><Fonts /><ProMotion /></>} durationInFrames={210} fps={30} width={1920} height={1080} />
    <Still id="V3FacesA" component={() => <><Fonts /><ProFaces mode="A" /></>} width={1920} height={1080} />
    <Still id="V3FacesB" component={() => <><Fonts /><ProFaces mode="B" /></>} width={1920} height={1080} />
    <Still id="V3PartsA" component={() => <><Fonts /><ProParts mode="A" /></>} width={1920} height={1080} />
    <Still id="V3PartsB" component={() => <><Fonts /><ProParts mode="B" /></>} width={1920} height={1080} />
    <Still id="V3AshaA" component={() => <><Fonts /><ProSheet who="asha" mode="A" /></>} width={1920} height={1080} />
    <Still id="V3AshaB" component={() => <><Fonts /><ProSheet who="asha" mode="B" /></>} width={1920} height={1080} />
    <Still id="V3KabirA" component={() => <><Fonts /><ProSheet who="kabir" mode="A" /></>} width={1920} height={1080} />
    <Still id="V3KabirB" component={() => <><Fonts /><ProSheet who="kabir" mode="B" /></>} width={1920} height={1080} />
    <Still id="V2Bedroom" component={() => <BedroomScene />} width={1920} height={1080} />
    <Still id="V2BedroomMood" component={() => <BedroomScene mood={1} />} width={1920} height={1080} />
    <Still id="V2Cafe" component={() => <CafeScene />} width={1920} height={1080} />
    <Still id="V2Poses" component={() => <><Fonts /><PoseSheet /></>} width={1920} height={1080} />
    <Still id="SheetAsha" component={() => <><Fonts /><CharacterSheet who="asha" /></>} width={1920} height={1080} />
    <Still id="SheetKabir" component={() => <><Fonts /><CharacterSheet who="kabir" /></>} width={1920} height={1080} />
  </>
);
