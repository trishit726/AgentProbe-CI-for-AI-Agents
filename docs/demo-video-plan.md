# AgentProbe Demo Video Plan

Target length: 2:45 to 3:00.

## Tone

Calm, founder-led, human, and urgent. Avoid generic hype. The emotional beat is confidence: developers already know testing matters; AgentProbe gives agents the same discipline.

## Voiceover Recommendation

Best option: record your own voice and clean it lightly. It will sound more human than most TTS and judges will feel the founder energy.

If using AI voice, try Hume Octave or Cartesia Sonic. Keep delivery warm and restrained, with light emphasis on "tests", "regression", and "before production".

## Timeline

| Time | Visual | Voiceover |
|---|---|---|
| 0:00 | Logo/probe beam, scorecard fades in | "You do not ship code without tests. So why are we shipping agents without them?" |
| 0:18 | Scenario battery list | "AgentProbe is CI for AI agents, native to Splunk." |
| 0:38 | Agent runs a scenario through MCP tools | "It drives an agent through realistic trust scenarios over Splunk data." |
| 1:05 | Judge panel cards appear | "A local fusion panel judges the decision from security, tooling, and evidence perspectives." |
| 1:32 | Hallucinated field fail | "Here, a version looks confident but fabricates a field. AgentProbe catches it." |
| 1:58 | v1 to v2 regression diff | "Then a prompt change improves two cases, but quietly breaks tool selection. That is the CI payoff." |
| 2:25 | Dashboard and HTML report | "Every run is scored, diffed, and written back as provenance." |
| 2:45 | Final logo + tagline | "AgentProbe: stop shipping untested agents." |

## Sound

- Soft switch for version toggle
- Subtle click for run start
- Small glassy ding for pass
- Low muted pulse for regression
- Music low, no vocals, no big cinematic hit

## Remotion Notes

- Use `useCurrentFrame()` and `interpolate()`, not CSS animations.
- Put images/audio in `public/`.
- Use `<Audio>` from `@remotion/media`.
- Keep captions readable and export a 16:9 video for Devpost.
