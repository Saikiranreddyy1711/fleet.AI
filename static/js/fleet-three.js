// Minimal Three.js Globe for the Portal
document.addEventListener('DOMContentLoaded', () => {
    const container = document.getElementById('hero-canvas');
    if (!container) return;

    const scene = new THREE.Scene();
    
    // Create Camera
    const camera = new THREE.PerspectiveCamera(45, window.innerWidth / window.innerHeight, 0.1, 1000);
    camera.position.z = 25; // Base distance

    // Setup WebGL Renderer with transparent background
    const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true });
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.setPixelRatio(window.devicePixelRatio);
    container.appendChild(renderer.domElement);

    // Create the Globe (Textured or Wireframe)
    const geometry = new THREE.SphereGeometry(6, 64, 64);
    // Use a soft sage/powder blue material
    const material = new THREE.MeshPhongMaterial({
        color: 0xDCE4CC, // pale sage
        emissive: 0x8ABAD8, // powder blue
        emissiveIntensity: 0.2,
        wireframe: true,
        transparent: true,
        opacity: 0.4
    });
    const globe = new THREE.Mesh(geometry, material);
    scene.add(globe);

    // Add lighting
    const ambientLight = new THREE.AmbientLight(0xffffff, 0.6);
    scene.add(ambientLight);

    const directionalLight = new THREE.DirectionalLight(0xffffff, 0.8);
    directionalLight.position.set(10, 20, 10);
    scene.add(directionalLight);

    // Add some orbiting route particles
    const particles = new THREE.Group();
    for(let i=0; i<30; i++) {
        const pGeo = new THREE.SphereGeometry(0.08, 8, 8);
        const pMat = new THREE.MeshBasicMaterial({ color: 0xF27A7A }); // coral
        const mesh = new THREE.Mesh(pGeo, pMat);
        
        // Random position on shell
        const phi = Math.acos( -1 + ( 2 * i ) / 30 );
        const theta = Math.sqrt( 30 * Math.PI ) * phi;
        const r = 6.2; // Slightly larger than globe
        
        mesh.position.setFromSphericalCoords(r, phi, theta);
        particles.add(mesh);
    }
    scene.add(particles);

    // Handle Window Resize
    window.addEventListener('resize', () => {
        camera.aspect = window.innerWidth / window.innerHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(window.innerWidth, window.innerHeight);
    });

    // Mouse parallax
    let mouseX = 0;
    let mouseY = 0;
    let targetX = 0;
    let targetY = 0;
    const windowHalfX = window.innerWidth / 2;
    const windowHalfY = window.innerHeight / 2;

    document.addEventListener('mousemove', (event) => {
        mouseX = (event.clientX - windowHalfX) * 0.001;
        mouseY = (event.clientY - windowHalfY) * 0.001;
    });

    // Sync Three.js with page scroll
    let scrollProgress = 0;
    window.addEventListener('scroll', () => {
        const maxScroll = document.documentElement.scrollHeight - window.innerHeight;
        scrollProgress = Math.min(1, Math.max(0, window.scrollY / maxScroll));
    });

    // Animation Loop
    function animate() {
        requestAnimationFrame(animate);

        // Slow rotation (accelerated slightly by scroll progress)
        const speedMultiplier = 1 + (scrollProgress * 2);
        
        globe.rotation.y += 0.001 * speedMultiplier;
        globe.rotation.x += 0.0005 * speedMultiplier;
        
        particles.rotation.y += 0.002 * speedMultiplier;
        particles.rotation.z -= 0.001 * speedMultiplier;

        // Camera zooms in slightly as we scroll down
        camera.position.z = 25 - (scrollProgress * 5);

        // Easing for parallax
        targetX = mouseX * 0.5;
        targetY = mouseY * 0.5;
        
        globe.rotation.y += 0.05 * (targetX - globe.rotation.y);
        globe.rotation.x += 0.05 * (targetY - globe.rotation.x);

        renderer.render(scene, camera);
    }
    animate();
});
