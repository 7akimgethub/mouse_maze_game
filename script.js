import * as THREE from 'https://unpkg.com/three@0.128.0/build/three.module.js';

// Scene, Camera, Renderer setup
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(75, window.innerWidth / window.innerHeight, 0.1, 1000);
const renderer = new THREE.WebGLRenderer();
renderer.setSize(window.innerWidth, window.innerHeight);
document.body.appendChild(renderer.domElement);

// Lighting
const ambientLight = new THREE.AmbientLight(0x404040); // soft white light
scene.add(ambientLight);
const directionalLight = new THREE.DirectionalLight(0xffffff, 0.5);
directionalLight.position.set(1, 1, 1).normalize();
scene.add(directionalLight);

// Maze configuration (simple 2D array)
const maze = [
    "##########",
    "#S       #",
    "# #### ###",
    "# #    # #",
    "# # ## # #",
    "# #  # # #",
    "# ## # # #",
    "#    #   #",
    "### #### #",
    "#        E",
    "##########"
];

const wallHeight = 2;
const cellSize = 2; // Size of each cell in the maze

// Build the maze
const walls = [];
for (let r = 0; r < maze.length; r++) {
    for (let c = 0; c < maze[r].length; c++) {
        if (maze[r][c] === '#') {
            const geometry = new THREE.BoxGeometry(cellSize, wallHeight, cellSize);
            const material = new THREE.MeshPhongMaterial({ color: 0x0000ff }); // Blue walls
            const wall = new THREE.Mesh(geometry, material);
            wall.position.set(c * cellSize - (maze[0].length * cellSize) / 2, wallHeight / 2, r * cellSize - (maze.length * cellSize) / 2);
            scene.add(wall);
            walls.push(wall);
        } else if (maze[r][c] === 'S') {
            camera.position.set(c * cellSize - (maze[0].length * cellSize) / 2, wallHeight / 2, r * cellSize - (maze.length * cellSize) / 2);
        }
    }
}

// Player movement and camera controls
let moveForward = false;
let moveBackward = false;
let moveLeft = false;
let moveRight = false;

const playerSpeed = 0.1;
const rotationSpeed = 0.02;

const velocity = new THREE.Vector3();
const direction = new THREE.Vector3();

document.addEventListener('keydown', (event) => {
    switch (event.code) {
        case 'KeyW':
            moveForward = true;
            break;
        case 'KeyS':
            moveBackward = true;
            break;
        case 'KeyA':
            moveLeft = true;
            break;
        case 'KeyD':
            moveRight = true;
            break;
    }
});

document.addEventListener('keyup', (event) => {
    switch (event.code) {
        case 'KeyW':
            moveForward = false;
            break;
        case 'KeyS':
            moveBackward = false;
            break;
        case 'KeyA':
            moveLeft = false;
            break;
        case 'KeyD':
            moveRight = false;
            break;
    }
});

document.addEventListener('mousemove', (event) => {
    camera.rotation.y -= event.movementX * rotationSpeed;
    camera.rotation.x -= event.movementY * rotationSpeed;
    camera.rotation.x = Math.max(-Math.PI / 2, Math.min(Math.PI / 2, camera.rotation.x)); // Limit vertical rotation
});

// Animation loop
function animate() {
    requestAnimationFrame(animate);

    velocity.set(0, 0, 0);

    direction.z = Number(moveForward) - Number(moveBackward);
    direction.x = Number(moveRight) - Number(moveLeft);
    direction.normalize(); // this ensures consistent movements in all directions

    if (moveForward || moveBackward) velocity.z -= direction.z * playerSpeed;
    if (moveLeft || moveRight) velocity.x -= direction.x * playerSpeed;

    camera.translateX(velocity.x);
    camera.translateZ(velocity.z);

    renderer.render(scene, camera);
}

animate();

// Handle window resize
window.addEventListener('resize', () => {
    camera.aspect = window.innerWidth / window.innerHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(window.innerWidth, window.innerHeight);
});
