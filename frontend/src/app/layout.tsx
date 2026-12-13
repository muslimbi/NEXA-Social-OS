import type { Metadata } from "next";
import "./globals.css";
export const metadata: Metadata = {
  title: "NEXA — Social, on your terms",
  description: "A category-driven social network and creator economy."
};
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}
