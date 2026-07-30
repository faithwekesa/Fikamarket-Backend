'use client';

import React from 'react';
import Link from 'next/link';
import Image from 'next/image';

export default function Home() {
  return (
    <>
      <section className="experiential-hero-fold">
        <div className="hero-bg-layer" />
        <div className="hero-center-branding-box">
          <h1 className="immersive-hero-title">Bringing the market to you.</h1>
          <p className="immersive-hero-subtitle">Fresh produce from trusted Zambian smallholder networks.</p>
        </div>
      </section>

      <main className="storytelling-container">
        
        <section className="narrative-content-section border-bottom">
          <div className="story-content-box text-center-box">
            <h2 className="narrative-section-title">About Us</h2>
            <p className="boxed-body-text">We don't promise quality, we guarantee quality at Fika Market. Access a seamless platform to locate premium agricultural produce that never compromises on standard.</p>
            <div className="btn-wrap-center">
              <Link href="/aboutus" className="btn-inline-readmore">Learn More About Us &rarr;</Link>
            </div>
          </div>
        </section>

        <section className="narrative-content-section border-bottom">
          <div className="story-content-box">
            <h2 className="narrative-section-title text-center">Why FikaMarket ?</h2>
            
            <div className="flex-row-wrap justify-between">
              
              <div className="why-feature-card">
                <div className="icon-wrapper">
                  <Image src="/verifiedicon.png" alt="Verified" fill style={{ objectFit: 'contain' }} />
                </div>
                <div>
                  <h3 className="card-headline">Verified Farmers</h3>
                  <p className="card-description">We strictly partner with dedicated, certified local smallholders who are fully committed to cultivating premium structural crop metrics for complete trading trust.</p>
                </div>
              </div>

              <div className="why-feature-card">
                <div className="icon-wrapper">
                  <Image src="/fairpricingicon.png" alt="Pricing" fill style={{ objectFit: 'contain' }} />
                </div>
                <div>
                  <h3 className="card-headline">Fair Pricing</h3>
                  <p className="card-description">Our infrastructure integrates recognized standard pricing metrics with global HDX frameworks to safeguard transparent values that benefit both smallholders and commercial networks.</p>
                </div>
              </div>

              <div className="why-feature-card">
                <div className="icon-wrapper farmer-offset">
                  <Image src="/farmericon.png" alt="Produce" fill style={{ objectFit: 'contain' }} />
                </div>
                <div>
                  <h3 className="card-headline">Fresh produce</h3>
                  <p className="card-description">We build a pure connection ecosystem that matches harvest outputs straight from farms to commercial buyers. </p>
                </div>
              </div>

            </div>
          </div>
        </section>

        <section className="narrative-content-section bg-slate-light">
          <div className="story-content-box">
            <h2 className="narrative-section-title text-center spacing-bottom">How It Works</h2>
            
            <div className="process-flow-grid-3">
              
              <div className="process-flow-column">
                <div className="process-graphic-badge">
                  <Image src="/farmericon.png" alt="List" fill style={{ objectFit: 'contain' }} />
                </div>
                <h3>1. Farmers List Produce</h3>
                <p>Farmers easily list their fresh produce directly from local pilot hubs.</p>
              </div>

              <div className="process-flow-column">
                <div className="process-graphic-badge is-round">
                  <Image src="/buyericon.jpg" alt="Browse" fill style={{ objectFit: 'cover', borderRadius: '50%' }} />
                </div>
                <h3>2. Buyers Browse</h3>
                <p>Buyers find exactly the quality agricultural produce they need.</p>
              </div>

              <div className="process-flow-column">
                <div className="process-graphic-badge is-round">
                  <Image src="/fikamarketicon.jpg" alt="Trade" fill style={{ objectFit: 'cover', borderRadius: '50%' }} />
                </div>
                <h3>3. Connect & Trade</h3>
                <p>Farmers and buyers connect and execute seamless local trades.</p>
              </div>

            </div>

            <div className="btn-wrap-center spacing-top">
              <Link href="/howitworks" className="btn-inline-readmore">See Detailed Process &rarr;</Link>
            </div>
          </div>
        </section>

      </main>
    </>
  );
}
