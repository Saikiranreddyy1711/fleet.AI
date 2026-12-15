// hero3d.js - Three.js Logistics Globe & GSAP Animations

document.addEventListener("DOMContentLoaded", () => {
    initThreeJS();
    initGSAP();
});

function initThreeJS() {
    const container = document.getElementById('hero-canvas-container');
    if (!container) return;

    // Scene setup
    const scene = new THREE.Scene();
    scene.background = null; // transparent to show CSS background if needed
    
    // We only want the globe on the right side of the screen
    const camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 0.1, 1000);
    camera.position.set(2, 1, 5); // Offset to the right

    const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.setPixelRatio(window.devicePixelRatio);
    container.appendChild(renderer.domElement);

    // Globe Create
    const sphereGeometry = new THREE.SphereGeometry(1.8, 64, 64);
    
    // Custom shader material for wireframe/glow effect
    const material = new THREE.MeshBasicMaterial({
        color: 0x39C0ED, // Electric Cyan
        wireframe: true,
        transparent: true,
        opacity: 0.15
    });
    
    const globe = new THREE.Mesh(sphereGeometry, material);
    globe.position.x = 2; // Move it to the right half of the screen
    scene.add(globe);

    // Add nodes (representing logistics hubs)
    const nodes = new THREE.Group();
    const nodeGeometry = new THREE.SphereGeometry(0.04, 16, 16);
    const nodeMaterial = new THREE.MeshBasicMaterial({ color: 0xFACC15 }); // Premium yellow

    for (let i = 0; i < 40; i++) {
        const phi = Math.acos(-1 + (2 * i) / 40);
        const theta = Math.sqrt(40 * Math.PI) * phi;
        
        const node = new THREE.Mesh(nodeGeometry, nodeMaterial);
        node.position.setFromSphericalCoords(1.8, phi, theta);
        nodes.add(node);
    }
    nodes.position.x = 2;
    scene.add(nodes);

    // Add Particles
    const particlesGeometry = new THREE.BufferGeometry();
    const particlesCount = 1000;
    const posArray = new Float32Array(particlesCount * 3);
    
    for(let i = 0; i < particlesCount * 3; i++) {
        posArray[i] = (Math.random() - 0.5) * 10;
    }
    
    particlesGeometry.setAttribute('position', new THREE.BufferAttribute(posArray, 3));
    const particlesMaterial = new THREE.PointsMaterial({
        size: 0.02,
        color: 0x283845,
        transparent: true,
        opacity: 0.4
    });
    
    const particlesMesh = new THREE.Points(particlesGeometry, particlesMaterial);
    scene.add(particlesMesh);

    // Animation Loop
    function animate() {
        requestAnimationFrame(animate);
        
        globe.rotation.y += 0.002;
        nodes.rotation.y += 0.002;
        particlesMesh.rotation.y -= 0.0005;
        
        renderer.render(scene, camera);
    }
    
    animate();

    // Handle Resize
    window.addEventListener('resize', () => {
        camera.aspect = window.innerWidth / window.innerHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(window.innerWidth, window.innerHeight);
    });

    // Mouse movement parallax
    let mouseX = 0;
    let mouseY = 0;
    document.addEventListener('mousemove', (event) => {
        mouseX = (event.clientX / window.innerWidth) - 0.5;
        mouseY = (event.clientY / window.innerHeight) - 0.5;
        
        gsap.to(globe.rotation, {
            x: mouseY * 0.5,
            y: "+=" + mouseX * 0.1,
            duration: 2
        });
        gsap.to(nodes.rotation, {
            x: mouseY * 0.5,
            y: "+=" + mouseX * 0.1,
            duration: 2
        });
    });
}

function initGSAP() {
    // Left panel animations
    const tl = gsap.timeline();
    
    tl.from('.hero-badge', { y: 20, opacity: 0, duration: 0.6, ease: "power3.out" })
      .from('.hero-title', { y: 30, opacity: 0, duration: 0.8, ease: "power3.out" }, "-=0.4")
      .from('.hero-subtitle', { y: 20, opacity: 0, duration: 0.6, ease: "power3.out" }, "-=0.6")
      .from('.hero-buttons a', { y: 20, opacity: 0, duration: 0.5, stagger: 0.1, ease: "back.out(1.7)" }, "-=0.4")
      .from('.hero-kpis .col-6', { y: 30, opacity: 0, duration: 0.6, stagger: 0.2, ease: "power3.out" }, "-=0.2");

    // Right panel floating cards continuous float
    gsap.to('.floating-panel-1', {
        y: -15,
        duration: 2.5,
        repeat: -1,
        yoyo: true,
        ease: "sine.inOut"
    });
    
    gsap.to('.floating-panel-2', {
        y: 15,
        duration: 3,
        repeat: -1,
        yoyo: true,
        ease: "sine.inOut",
        delay: 0.5
    });
}
