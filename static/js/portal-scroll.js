document.addEventListener('DOMContentLoaded', () => {
    // Wait for GSAP and ScrollTrigger to be ready
    gsap.registerPlugin(ScrollTrigger);

    // 1. Setup Three.js interactions if the canvas exists
    let globeScale = 1;
    let cameraZ = 15;

    // 2. The Master Portal Timeline
    const tl = gsap.timeline({
        scrollTrigger: {
            trigger: ".portal-story-section",
            start: "top top",
            end: "+=8000", // Large scroll distance for full story
            pin: true,
            scrub: 1, // Smooth scrubbing
        }
    });

    // A. 0% - 10%: Initial fade out of Hero text and KPI cards
    tl.to(".hero-left", { opacity: 0, x: -50, duration: 0.5 }, 0)
      .to(".hero-right", { opacity: 0, x: 50, duration: 0.5 }, 0)
      .to(".scroll-indicator", { opacity: 0, duration: 0.2 }, 0)
      .to(".navbar", { background: "rgba(252, 248, 243, 0.4)", height: "60px", duration: 0.5 }, 0);

    // B. 10% - 25%: Portal Zoom (Scaling the PNG directly)
    tl.to("#hero-image", { scale: 6.5, transformOrigin: "50% 50%", duration: 2 }, 0.5)
      .to("#hero-image", { opacity: 0.1, filter: "blur(10px)", duration: 0.5 }, 2.5); // Fade and blur it out once we are inside

    // Show Timeline and Right Dots
    tl.to(".story-timeline", { opacity: 1, duration: 0.5 }, 2.8)
      .to(".right-progress-dots", { opacity: 1, duration: 0.5 }, 2.8);

    // C. SCENE 01: Smart Fleet
    tl.to(".scene-01", { autoAlpha: 1, duration: 0.5 }, 2.8)
      .to(".scene-01 .story-card", { y: -20, duration: 1 }, 2.8)
      .to(".timeline-item[data-scene='1']", { opacity: 1, duration: 0.1 }, 2.8)
      .to(".progress-dot[data-scene='1']", { className: "+=active", duration: 0.1 }, 2.8)
      .to(".scene-01", { autoAlpha: 0, scale: 1.1, filter: "blur(5px)", duration: 0.5 }, 4.0)
      .to(".timeline-item[data-scene='1']", { opacity: 0.4, duration: 0.1 }, 4.0)
      .to(".progress-dot[data-scene='1']", { className: "-=active", duration: 0.1 }, 4.0);

    // D. SCENE 02: AI Intelligence
    tl.to(".scene-02", { autoAlpha: 1, duration: 0.5 }, 4.0)
      .to(".scene-02 .story-card", { y: -20, duration: 1 }, 4.0)
      .to(".timeline-item[data-scene='2']", { opacity: 1, duration: 0.1 }, 4.0)
      .to(".progress-dot[data-scene='2']", { className: "+=active", duration: 0.1 }, 4.0)
      .to(".scene-02", { autoAlpha: 0, scale: 1.1, filter: "blur(5px)", duration: 0.5 }, 5.2)
      .to(".timeline-item[data-scene='2']", { opacity: 0.4, duration: 0.1 }, 5.2)
      .to(".progress-dot[data-scene='2']", { className: "-=active", duration: 0.1 }, 5.2);

    // E. SCENE 03: Fleet Types
    tl.to(".scene-03", { autoAlpha: 1, duration: 0.5 }, 5.2)
      .to(".scene-03 .story-card", { y: -20, duration: 1 }, 5.2)
      .to(".timeline-item[data-scene='3']", { opacity: 1, duration: 0.1 }, 5.2)
      .to(".progress-dot[data-scene='3']", { className: "+=active", duration: 0.1 }, 5.2)
      .to(".scene-03", { autoAlpha: 0, scale: 1.1, filter: "blur(5px)", duration: 0.5 }, 6.4)
      .to(".timeline-item[data-scene='3']", { opacity: 0.4, duration: 0.1 }, 6.4)
      .to(".progress-dot[data-scene='3']", { className: "-=active", duration: 0.1 }, 6.4);

    // F. SCENE 04: Automation
    tl.to(".scene-04", { autoAlpha: 1, duration: 0.5 }, 6.4)
      .to(".scene-04 .story-card", { y: -20, duration: 1 }, 6.4)
      .to(".timeline-item[data-scene='4']", { opacity: 1, duration: 0.1 }, 6.4)
      .to(".progress-dot[data-scene='4']", { className: "+=active", duration: 0.1 }, 6.4)
      .to(".scene-04", { autoAlpha: 0, scale: 1.1, filter: "blur(5px)", duration: 0.5 }, 7.6)
      .to(".timeline-item[data-scene='4']", { opacity: 0.4, duration: 0.1 }, 7.6)
      .to(".progress-dot[data-scene='4']", { className: "-=active", duration: 0.1 }, 7.6);

    // G. SCENE 05: Security
    tl.to(".scene-05", { autoAlpha: 1, duration: 0.5 }, 7.6)
      .to(".scene-05 .story-card", { y: -20, duration: 1 }, 7.6)
      .to(".timeline-item[data-scene='5']", { opacity: 1, duration: 0.1 }, 7.6)
      .to(".progress-dot[data-scene='5']", { className: "+=active", duration: 0.1 }, 7.6)
      .to(".scene-05", { autoAlpha: 0, scale: 1.1, filter: "blur(5px)", duration: 0.5 }, 8.8)
      .to(".timeline-item[data-scene='5']", { opacity: 0.4, duration: 0.1 }, 8.8)
      .to(".progress-dot[data-scene='5']", { className: "-=active", duration: 0.1 }, 8.8);
      
    // H. Exit Portal - pull back
    tl.to(".story-timeline", { opacity: 0, duration: 0.5 }, 8.8)
      .to(".right-progress-dots", { opacity: 0, duration: 0.5 }, 8.8)
      .to("#hero-image", { scale: 1, opacity: 1, filter: "blur(0px)", transformOrigin: "50% 50%", duration: 2 }, 8.8);
});
