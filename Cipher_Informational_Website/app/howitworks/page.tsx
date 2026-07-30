'use client';

import React from 'react';
import Link from 'next/link';
import Image from 'next/image';

export default function HowItWorks() {
  const steps = [
    {
      src: '/farmericon.png',
      title: '1. Farmers Register Produce',
      desc1: 'Local smallholder farmers register their latest crop yields with our database framework system. They log critical parameters including specific crop varieties (White Maize, Soyabeans, Challimbana Groundnuts), total weight metrics in kilograms, and their regional aggregation source point (Chipata Collection Centers or Petauke Collection Centers).',
      desc2: 'This simple step brings immediate digital visibility to grain volume that would otherwise remain disconnected from primary commercial channels.',
      imageLeft: false,
      isRound: false
    },
    {
      src: '/fikamarketicon.jpg',
      title: '2. FikaMarket Posts Offers',
      desc1: 'Once a crop volume registration is completed, the FikaMarket digital infrastructure board immediately formats and hosts the entry. The platform transforms the raw crop information into clean, live, open wholesale listing matrices visible to major food processing operations throughout the region.',
      desc2: 'We map and monitor regional baseline market tracking values alongside these volumes to ensure that both sides operate with fair, transparent parameters before closing agreements.',
      imageLeft: true,
      isRound: true
    },
    {
      src: '/buyericon.jpg',
      title: '3. Buyers Secure Purchases',
      desc1: 'Commercial milling corporations, feed producers, and food manufacturers securely browse live inventory rows. When they find the required quality grade and volume metrics, they generate a direct order request detailing preferred mobile money channels or bank transfer networks.',
      desc2: 'Because FikaMarket stays out of the actual transport handling, buyers map out direct trade links and clear transactional payments efficiently, boosting local financial inclusion directly at the origin point.',
      imageLeft: false,
      isRound: true
    }
  ];

  return (
    <main style={{ width: '100%', display: 'flex', flexDirection: 'column', alignItems: 'center', backgroundColor: '#ffffff', paddingBottom: '80px' }}>
      <section style={{ width: '100%', padding: '20px 0', display: 'flex', justifyContent: 'center' }}>
        <div style={{ width: '100%', maxWidth: '1200px', padding: '0 24px', display: 'flex', flexDirection: 'column' }}>
          
          <h1 style={{ fontSize: '42px', marginBottom: '12px', color: '#1b5e20', fontWeight: '800', textAlign: 'center' }}>How It Works</h1>
          <p style={{ textAlign: 'center', marginBottom: '80px', color: '#4a5568', fontSize: '18px', fontWeight: '500' }}>From farm to market in just 3 easy steps.</p>
          
          <div style={{ display: 'flex', flexDirection: 'column', gap: '100px', width: '100%', maxWidth: '1000px', margin: '0 auto' }}>
            {steps.map((step, i) => (
              <div key={i} style={{ display: 'grid', gridTemplateColumns: step.imageLeft ? '0.4fr 1.6fr' : '1.6fr 0.4fr', gap: '60px', alignItems: 'center', width: '100%' }}>
                
                {!step.imageLeft && (
                  <div style={{ display: 'flex', flexDirection: 'column', textAlign: 'left' }}>
                    <h3 style={{ fontSize: '24px', fontWeight: '800', color: '#1b5e20', marginBottom: '20px' }}>{step.title}</h3>
                    <p style={{ fontSize: '16px', color: '#000000', textAlign: 'justify', lineHeight: '1.8', marginBottom: '16px', fontWeight: '400' }}>{step.desc1}</p>
                    <p style={{ fontSize: '16px', color: '#000000', textAlign: 'justify', lineHeight: '1.8', fontWeight: '400' }}>{step.desc2}</p>
                  </div>
                )}

                <div style={{ display: 'flex', justifyContent: 'center' }}>
                  <div style={{ backgroundColor: 'rgba(27, 94, 32, 0.08)', borderRadius: '50%', padding: '24px', width: '140px', height: '140px', display: 'flex', alignItems: 'center', justifyContent: 'center', border: '4px solid #ffffff', boxShadow: '0 8px 30px rgba(27,94,32,0.12)' }}>
                    <div style={{ position: 'relative', width: '80px', height: '80px' }}>
                      <Image src={step.src} alt="Step Graphic" fill style={step.isRound ? { objectFit: 'cover', borderRadius: '50%' } : { objectFit: 'contain' }} />
                    </div>
                  </div>
                </div>

                {step.imageLeft && (
                  <div style={{ display: 'flex', flexDirection: 'column', textAlign: 'left' }}>
                    <h3 style={{ fontSize: '24px', fontWeight: '800', color: '#1b5e20', marginBottom: '20px' }}>{step.title}</h3>
                    <p style={{ fontSize: '16px', color: '#000000', textAlign: 'justify', lineHeight: '1.8', marginBottom: '16px', fontWeight: '400' }}>{step.desc1}</p>
                    <p style={{ fontSize: '16px', color: '#000000', textAlign: 'justify', lineHeight: '1.8', fontWeight: '400' }}>{step.desc2}</p>
                  </div>
                )}

              </div>
            ))}
          </div>

          <div style={{ width: '100%', maxWidth: '840px', padding: '40px 20px 20px 20px', textAlign: 'center', margin: '80px auto 0 auto', borderTop: '1px solid #edf2f7' }}>
            <Link href="/contactus" style={{ display: 'inline-block', backgroundColor: '#ffffff', color: '#1b5e20', padding: '12px 36px', borderRadius: '30px', fontSize: '15px', fontWeight: '700', textDecoration: 'none', border: '1px solid #1b5e20', boxShadow: '0 4px 15px rgba(27,94,32,0.06)', transition: 'all 0.2s ease' }} onMouseEnter={(e) => { e.currentTarget.style.backgroundColor = '#1b5e20'; e.currentTarget.style.color = '#ffffff'; }} onMouseLeave={(e) => { e.currentTarget.style.backgroundColor = '#ffffff'; e.currentTarget.style.color = '#1b5e20'; }}>Contact Us</Link>
          </div>
          
        </div>
      </section>
    </main>
  );
}
