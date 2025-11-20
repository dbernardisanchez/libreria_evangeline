class Firefly {
    constructor() {
        this.x = Math.random() * window.innerWidth;
        this.y = Math.random() * window.innerHeight;
        this.size = Math.random() * 3 + 1;
        this.speedX = Math.random() * 1 - 0.5;
        this.speedY = Math.random() * 1 - 0.5;
        this.opacity = Math.random() * 0.5 + 0.3;
        this.glow = 0;
        this.glowSpeed = Math.random() * 0.05 + 0.02;
    }
    
    update() {
        this.x += this.speedX;
        this.y += this.speedY;
        
        // Rebote en bordes
        if (this.x <= 0 || this.x >= window.innerWidth) this.speedX *= -1;
        if (this.y <= 0 || this.y >= window.innerHeight) this.speedY *= -1;
        
        // Efecto de brillo
        this.glow += this.glowSpeed;
        if (this.glow > 1 || this.glow < 0) this.glowSpeed *= -1;
    }
    
    draw(ctx) {
        ctx.save();
        ctx.globalAlpha = this.opacity * (0.5 + 0.5 * Math.abs(Math.sin(this.glow)));
        
        // Cuerpo de la luciérnaga
        ctx.fillStyle = '#98FB98'; // Verde claro
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
        ctx.fill();
        
        // Brillo
        ctx.shadowBlur = 10;
        ctx.shadowColor = '#98FB98';
        ctx.fill();
        
        ctx.restore();
    }
}

class Fireflies {
    constructor() {
        this.canvas = document.createElement('canvas');
        this.ctx = this.canvas.getContext('2d');
        this.fireflies = [];
        this.numberOfFireflies = 15;
        
        this.init();
    }
    
    init() {
        this.canvas.id = 'fireflies-canvas';
        this.canvas.style.position = 'fixed';
        this.canvas.style.top = '0';
        this.canvas.style.left = '0';
        this.canvas.style.width = '100%';
        this.canvas.style.height = '100%';
        this.canvas.style.pointerEvents = 'none';
        this.canvas.style.zIndex = '-1';
        
        document.getElementById('fireflies').appendChild(this.canvas);
        
        this.resize();
        window.addEventListener('resize', () => this.resize());
        
        // Crear luciérnagas
        for (let i = 0; i < this.numberOfFireflies; i++) {
            this.fireflies.push(new Firefly());
        }
        
        this.animate();
    }
    
    resize() {
        this.canvas.width = window.innerWidth;
        this.canvas.height = window.innerHeight;
    }
    
    animate() {
        this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);
        
        this.fireflies.forEach(firefly => {
            firefly.update();
            firefly.draw(this.ctx);
        });
        
        requestAnimationFrame(() => this.animate());
    }
}

// Inicializar cuando el DOM esté listo
document.addEventListener('DOMContentLoaded', () => {
    new Fireflies();
});