import { loadFont as loadGeist } from "@remotion/google-fonts/Geist";
import { loadFont as loadGeistMono } from "@remotion/google-fonts/GeistMono";

export const FPS = 30;
export const geist = loadGeist().fontFamily;
export const geistMono = loadGeistMono().fontFamily;

// AgentProbe "Agentic Crystalline Light" tokens
export const C = {
  bg: "#f5f4f0",
  linen: "#faf9f7",
  ink: "#111111",
  emerald: "#16a34a",
  emeraldSignal: "#4ade80",
  violet: "#7c3aed",
  amber: "#b45309",
  cobalt: "#2563eb",
  muted: "rgba(17,17,17,0.55)",
  faint: "rgba(17,17,17,0.38)",
  border: "rgba(0,0,0,0.08)",
  card: "rgba(255,255,255,0.72)",
};

// Scene timing (frames @ 30fps)
export const DUR = {
  part1: 33 * FPS, // problem
  part2: 48 * FPS, // solution + architecture
  demoDefault: 90 * FPS, // placeholder length for the recorded demo
};
