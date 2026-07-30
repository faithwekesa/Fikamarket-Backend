'use client';

import React from 'react';
import Link from 'next/link';
import Image from 'next/image';
import { usePathname } from 'next/navigation';
import './globals.css';

export default function RootLayout({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();

  return (
    <html lang="en">
      <head>
        <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
        <link rel="preconnect" href="https://googleapis.com" />
        <link rel="preconnect" href="https://gstatic.com" crossOrigin="anonymous" />
        <link href="https://googleapis.com/css2?family=Montserrat:ital,wght@0,100..0,900;1,100..0,900&display=swap" rel="stylesheet" />
      </head>
      
      <body style={{ display: 'flex', flexDirection: 'column', minHeight: '100vh', margin: 0, padding: 0 }}>
        <div className="hero-anchored-nav-bar-global">
          <div className="nav-bar-inner">
            <div className="nav-inline-logo">
              <Link href="/">
                <div style={{ position: 'relative', width: '130px', height: '36px' }}>
                  <Image src="/fikamarketlogo.png" alt="FikaMarket Logo" fill style={{ objectFit: 'contain' }} priority />
                </div>
              </Link>
            </div>
            <nav className="anchored-nav-links">
              <Link href="/" className={pathname === '/' ? 'active' : ''}>Home</Link>
              <Link href="/aboutus" className={pathname === '/aboutus' ? 'active' : ''}>About Us</Link>
              <Link href="/howitworks" className={pathname === '/howitworks' ? 'active' : ''}>How It Works</Link>
              <Link href="/contactus" className={pathname === '/contactus' ? 'active' : ''}>Contact</Link>
            </nav>
          </div>
        </div>

        <div className={pathname === '/' ? '' : 'subpage-main-wrap'} style={{ flex: '1 0 auto', width: '100%' }}>
          {children}
        </div>

        <div className="footer-container-box">
          <footer className="footer-inner">
            <div className="footer-col-left">
              <h3 className="footer-logo-text">FikaMarket</h3>
              <p className="footer-meta-date">2026 FikaMarket</p>
            </div>
            <div className="footer-col-middle-stack">
              <h4>Quick Links</h4>
              <Link href="/">Home</Link>
              <Link href="/aboutus">About Us</Link>
              <Link href="/howitworks">How It Works</Link>
              <Link href="/contactus">Contact Us</Link>
            </div>
            <div className="footer-col-right-stack">
              <h4>Contact</h4>
              <p>📞 +2601234570</p>
              <p>✉️ info@fikamarket.com</p>
            </div>
          </footer>
        </div>
      </body>
    </html>
  );
}
