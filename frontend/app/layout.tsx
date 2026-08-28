import type { Metadata } from "next";

import "./globals.css";

export const metadata: Metadata = {
  title: "How Cooked Am I?",
  description:
    "Find out how ready you actually are for your next IT role.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}