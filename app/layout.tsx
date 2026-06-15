import React from "react"
import type { Metadata } from 'next'
import { Geist, Geist_Mono, IBM_Plex_Sans } from 'next/font/google'
import { Courier_Prime } from 'next/font/google'
import { Analytics } from '@vercel/analytics/next'
import './globals.css'

const _geist = Geist({ subsets: ["latin"] });
const _geistMono = Geist_Mono({ subsets: ["latin"] });
const _courierPrime = Courier_Prime({ weight: ["400", "700"], subsets: ["latin"] });
const _ibmPlexSans = IBM_Plex_Sans({ weight: ["300", "400", "500", "600"], subsets: ["latin"] });

export const metadata: Metadata = {
  title: 'AgentProbe: Aletheia — CI for AI Agents',
  description: 'AgentProbe is a Splunk-native trust harness for testing, scoring, and regression-checking AI agents before production.',
  keywords: ['Splunk', 'agentic ops', 'AI agents', 'agent evaluation', 'MCP', 'CI for agents'],
  authors: [{ name: 'Trishit' }],
  openGraph: {
    title: 'AgentProbe: Aletheia — CI for AI Agents',
    description: 'A Splunk-native trust harness for agentic ops.',
    type: 'website',
    url: 'https://github.com/trishit726/AgentProbe-CI-for-AI-Agents',
    siteName: 'AgentProbe',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'AgentProbe: Aletheia — CI for AI Agents',
    description: 'CI for AI agents, native to Splunk.',
  },
  icons: {
    icon: [
      {
        url: '/icon-light-32x32.png',
        media: '(prefers-color-scheme: light)',
      },
      {
        url: '/icon-dark-32x32.png',
        media: '(prefers-color-scheme: dark)',
      },
      {
        url: '/icon.svg',
        type: 'image/svg+xml',
      },
    ],
    apple: '/apple-icon.png',
  },
}

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode
}>) {
  return (
    <html lang="en">
      <body className={`font-sans antialiased`}>
        {children}
        <Analytics />
      </body>
    </html>
  )
}
