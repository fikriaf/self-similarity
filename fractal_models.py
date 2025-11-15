import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

class FractalModels:
    """
    Koleksi berbagai model fractal
    """
    
    @staticmethod
    def mandelbrot_set(width=800, height=800, max_iter=100, 
                       xmin=-2.5, xmax=1.0, ymin=-1.25, ymax=1.25):
        """
        Mandelbrot Set - Fractal paling terkenal
        """
        print("🎨 Generating Mandelbrot Set...")
        
        x = np.linspace(xmin, xmax, width)
        y = np.linspace(ymin, ymax, height)
        X, Y = np.meshgrid(x, y)
        C = X + 1j * Y
        
        Z = np.zeros_like(C)
        M = np.zeros(C.shape)
        
        for i in range(max_iter):
            mask = np.abs(Z) <= 2
            Z[mask] = Z[mask]**2 + C[mask]
            M[mask] = i
        
        print("✓ Mandelbrot Set generated!")
        return M
    
    @staticmethod
    def julia_set(width=800, height=800, max_iter=100, c=-0.7+0.27015j,
                  xmin=-1.5, xmax=1.5, ymin=-1.5, ymax=1.5):
        """
        Julia Set - Variasi dari Mandelbrot
        """
        print(f"🎨 Generating Julia Set (c={c})...")
        
        x = np.linspace(xmin, xmax, width)
        y = np.linspace(ymin, ymax, height)
        X, Y = np.meshgrid(x, y)
        Z = X + 1j * Y
        
        M = np.zeros(Z.shape)
        
        for i in range(max_iter):
            mask = np.abs(Z) <= 2
            Z[mask] = Z[mask]**2 + c
            M[mask] = i
        
        print("✓ Julia Set generated!")
        return M
    
    @staticmethod
    def sierpinski_carpet(iterations=5):
        """
        Sierpinski Carpet - Fractal 2D
        """
        print(f"🎨 Generating Sierpinski Carpet (iterations={iterations})...")
        
        size = 3**iterations
        carpet = np.ones((size, size))
        
        def remove_middle(arr, level):
            if level == 0:
                return
            
            step = 3**level
            for i in range(0, arr.shape[0], step):
                for j in range(0, arr.shape[1], step):
                    # Remove middle square
                    third = step // 3
                    arr[i+third:i+2*third, j+third:j+2*third] = 0
            
            remove_middle(arr, level - 1)
        
        remove_middle(carpet, iterations - 1)
        
        print("✓ Sierpinski Carpet generated!")
        return carpet
    
    @staticmethod
    def koch_snowflake(iterations=5):
        """
        Koch Snowflake - Fractal kurva
        """
        print(f"🎨 Generating Koch Snowflake (iterations={iterations})...")
        
        def koch_curve(p1, p2, iterations):
            if iterations == 0:
                return [p1, p2]
            
            # Divide line into 3 parts
            dx = (p2[0] - p1[0]) / 3
            dy = (p2[1] - p1[1]) / 3
            
            a = p1
            b = (p1[0] + dx, p1[1] + dy)
            d = (p1[0] + 2*dx, p1[1] + 2*dy)
            e = p2
            
            # Calculate peak point
            angle = np.pi / 3  # 60 degrees
            cx = b[0] + dx * np.cos(angle) - dy * np.sin(angle)
            cy = b[1] + dx * np.sin(angle) + dy * np.cos(angle)
            c = (cx, cy)
            
            # Recursively apply to each segment
            points = []
            points.extend(koch_curve(a, b, iterations - 1)[:-1])
            points.extend(koch_curve(b, c, iterations - 1)[:-1])
            points.extend(koch_curve(c, d, iterations - 1)[:-1])
            points.extend(koch_curve(d, e, iterations - 1))
            
            return points
        
        # Create equilateral triangle
        size = 1.0
        p1 = (0, 0)
        p2 = (size, 0)
        p3 = (size/2, size * np.sqrt(3)/2)
        
        # Apply Koch curve to each side
        side1 = koch_curve(p1, p2, iterations)
        side2 = koch_curve(p2, p3, iterations)
        side3 = koch_curve(p3, p1, iterations)
        
        points = side1[:-1] + side2[:-1] + side3[:-1]
        
        print("✓ Koch Snowflake generated!")
        return np.array(points)
    
    @staticmethod
    def dragon_curve(iterations=12):
        """
        Dragon Curve - Fractal yang menarik
        """
        print(f"🎨 Generating Dragon Curve (iterations={iterations})...")
        
        def turn_sequence(n):
            if n == 0:
                return []
            
            prev = turn_sequence(n - 1)
            return prev + [1] + [1 - x for x in reversed(prev)]
        
        turns = turn_sequence(iterations)
        
        # Generate points
        x, y = 0, 0
        dx, dy = 1, 0
        points = [(x, y)]
        
        for turn in turns:
            x += dx
            y += dy
            points.append((x, y))
            
            if turn == 1:  # Turn left
                dx, dy = -dy, dx
            else:  # Turn right
                dx, dy = dy, -dx
        
        print("✓ Dragon Curve generated!")
        return np.array(points)
    
    @staticmethod
    def barnsley_fern(num_points=50000):
        """
        Barnsley Fern - Fractal yang menyerupai pakis
        """
        print(f"🎨 Generating Barnsley Fern ({num_points:,} points)...")
        
        x, y = 0, 0
        points = []
        
        for _ in range(num_points):
            r = np.random.random()
            
            if r < 0.01:  # Stem
                x_new = 0
                y_new = 0.16 * y
            elif r < 0.86:  # Smaller leaflets
                x_new = 0.85 * x + 0.04 * y
                y_new = -0.04 * x + 0.85 * y + 1.6
            elif r < 0.93:  # Largest left leaflet
                x_new = 0.2 * x - 0.26 * y
                y_new = 0.23 * x + 0.22 * y + 1.6
            else:  # Largest right leaflet
                x_new = -0.15 * x + 0.28 * y
                y_new = 0.26 * x + 0.24 * y + 0.44
            
            x, y = x_new, y_new
            points.append((x, y))
        
        print("✓ Barnsley Fern generated!")
        return np.array(points)
    
    @staticmethod
    def levy_c_curve(iterations=12):
        """
        Levy C Curve - Fractal kurva
        """
        print(f"🎨 Generating Levy C Curve (iterations={iterations})...")
        
        def levy_curve(p1, p2, iterations):
            if iterations == 0:
                return [p1, p2]
            
            # Calculate midpoint and perpendicular
            mx = (p1[0] + p2[0]) / 2
            my = (p1[1] + p2[1]) / 2
            
            dx = p2[0] - p1[0]
            dy = p2[1] - p1[1]
            
            # Rotate 45 degrees and scale
            px = mx - dy / 2
            py = my + dx / 2
            
            mid = (px, py)
            
            # Recursively apply
            points = levy_curve(p1, mid, iterations - 1)[:-1]
            points.extend(levy_curve(mid, p2, iterations - 1))
            
            return points
        
        p1 = (0, 0)
        p2 = (1, 0)
        points = levy_curve(p1, p2, iterations)
        
        print("✓ Levy C Curve generated!")
        return np.array(points)

def visualize_all_fractals():
    """
    Visualisasi semua model fractal
    """
    print("\n" + "="*60)
    print("VISUALISASI SEMUA MODEL FRACTAL")
    print("="*60 + "\n")
    
    fig = plt.figure(figsize=(18, 12))
    
    # 1. Mandelbrot Set
    print("\n[1/7] Mandelbrot Set")
    ax1 = plt.subplot(3, 3, 1)
    mandelbrot = FractalModels.mandelbrot_set(width=400, height=400, max_iter=50)
    ax1.imshow(mandelbrot, cmap='hot', extent=[-2.5, 1.0, -1.25, 1.25])
    ax1.set_title('Mandelbrot Set', fontweight='bold', fontsize=12)
    ax1.axis('off')
    
    # 2. Julia Set
    print("\n[2/7] Julia Set")
    ax2 = plt.subplot(3, 3, 2)
    julia = FractalModels.julia_set(width=400, height=400, max_iter=50)
    ax2.imshow(julia, cmap='twilight', extent=[-1.5, 1.5, -1.5, 1.5])
    ax2.set_title('Julia Set', fontweight='bold', fontsize=12)
    ax2.axis('off')
    
    # 3. Sierpinski Carpet
    print("\n[3/7] Sierpinski Carpet")
    ax3 = plt.subplot(3, 3, 3)
    carpet = FractalModels.sierpinski_carpet(iterations=5)
    ax3.imshow(carpet, cmap='binary', interpolation='nearest')
    ax3.set_title('Sierpinski Carpet', fontweight='bold', fontsize=12)
    ax3.axis('off')
    
    # 4. Koch Snowflake
    print("\n[4/7] Koch Snowflake")
    ax4 = plt.subplot(3, 3, 4)
    koch = FractalModels.koch_snowflake(iterations=4)
    ax4.plot(koch[:, 0], koch[:, 1], 'b-', linewidth=0.5)
    ax4.fill(koch[:, 0], koch[:, 1], alpha=0.3)
    ax4.set_title('Koch Snowflake', fontweight='bold', fontsize=12)
    ax4.set_aspect('equal')
    ax4.axis('off')
    
    # 5. Dragon Curve
    print("\n[5/7] Dragon Curve")
    ax5 = plt.subplot(3, 3, 5)
    dragon = FractalModels.dragon_curve(iterations=12)
    ax5.plot(dragon[:, 0], dragon[:, 1], 'r-', linewidth=0.5)
    ax5.set_title('Dragon Curve', fontweight='bold', fontsize=12)
    ax5.set_aspect('equal')
    ax5.axis('off')
    
    # 6. Barnsley Fern
    print("\n[6/7] Barnsley Fern")
    ax6 = plt.subplot(3, 3, 6)
    fern = FractalModels.barnsley_fern(num_points=30000)
    ax6.scatter(fern[:, 0], fern[:, 1], s=0.1, c='green', alpha=0.5)
    ax6.set_title('Barnsley Fern', fontweight='bold', fontsize=12)
    ax6.set_aspect('equal')
    ax6.axis('off')
    
    # 7. Levy C Curve
    print("\n[7/7] Levy C Curve")
    ax7 = plt.subplot(3, 3, 7)
    levy = FractalModels.levy_c_curve(iterations=12)
    ax7.plot(levy[:, 0], levy[:, 1], 'm-', linewidth=0.5)
    ax7.set_title('Levy C Curve', fontweight='bold', fontsize=12)
    ax7.set_aspect('equal')
    ax7.axis('off')
    
    # 8. Mandelbrot Zoom
    print("\n[8/7] Mandelbrot Zoom")
    ax8 = plt.subplot(3, 3, 8)
    mandelbrot_zoom = FractalModels.mandelbrot_set(
        width=400, height=400, max_iter=100,
        xmin=-0.8, xmax=-0.4, ymin=-0.2, ymax=0.2
    )
    ax8.imshow(mandelbrot_zoom, cmap='hot', extent=[-0.8, -0.4, -0.2, 0.2])
    ax8.set_title('Mandelbrot (Zoomed)', fontweight='bold', fontsize=12)
    ax8.axis('off')
    
    # 9. Julia Set Variation
    print("\n[9/7] Julia Set Variation")
    ax9 = plt.subplot(3, 3, 9)
    julia2 = FractalModels.julia_set(width=400, height=400, max_iter=50, c=-0.4+0.6j)
    ax9.imshow(julia2, cmap='viridis', extent=[-1.5, 1.5, -1.5, 1.5])
    ax9.set_title('Julia Set (Variation)', fontweight='bold', fontsize=12)
    ax9.axis('off')
    
    plt.suptitle('KOLEKSI MODEL FRACTAL', fontsize=16, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.savefig('fractal_models_collection.png', dpi=300, bbox_inches='tight')
    print("\n✓ Visualisasi disimpan sebagai 'fractal_models_collection.png'")
    plt.show()

def interactive_menu():
    """
    Menu interaktif untuk memilih fractal
    """
    print("\n" + "="*60)
    print("FRACTAL MODELS - INTERACTIVE MENU")
    print("="*60)
    print("\nPilih fractal yang ingin di-generate:")
    print("  1. Mandelbrot Set")
    print("  2. Julia Set")
    print("  3. Sierpinski Carpet")
    print("  4. Koch Snowflake")
    print("  5. Dragon Curve")
    print("  6. Barnsley Fern")
    print("  7. Levy C Curve")
    print("  8. Tampilkan SEMUA (Koleksi)")
    print("  0. Exit")
    
    choice = input("\nPilihan (0-8) [default: 8]: ").strip()
    
    if choice == "1":
        mandelbrot = FractalModels.mandelbrot_set(width=800, height=800, max_iter=100)
        plt.figure(figsize=(10, 10))
        plt.imshow(mandelbrot, cmap='hot', extent=[-2.5, 1.0, -1.25, 1.25])
        plt.title('Mandelbrot Set', fontweight='bold', fontsize=14)
        plt.colorbar(label='Iterations')
        plt.savefig('mandelbrot.png', dpi=300, bbox_inches='tight')
        plt.show()
        
    elif choice == "2":
        julia = FractalModels.julia_set(width=800, height=800, max_iter=100)
        plt.figure(figsize=(10, 10))
        plt.imshow(julia, cmap='twilight', extent=[-1.5, 1.5, -1.5, 1.5])
        plt.title('Julia Set', fontweight='bold', fontsize=14)
        plt.colorbar(label='Iterations')
        plt.savefig('julia.png', dpi=300, bbox_inches='tight')
        plt.show()
        
    elif choice == "3":
        carpet = FractalModels.sierpinski_carpet(iterations=6)
        plt.figure(figsize=(10, 10))
        plt.imshow(carpet, cmap='binary', interpolation='nearest')
        plt.title('Sierpinski Carpet', fontweight='bold', fontsize=14)
        plt.axis('off')
        plt.savefig('sierpinski_carpet.png', dpi=300, bbox_inches='tight')
        plt.show()
        
    elif choice == "4":
        koch = FractalModels.koch_snowflake(iterations=5)
        plt.figure(figsize=(10, 10))
        plt.plot(koch[:, 0], koch[:, 1], 'b-', linewidth=1)
        plt.fill(koch[:, 0], koch[:, 1], alpha=0.3)
        plt.title('Koch Snowflake', fontweight='bold', fontsize=14)
        plt.axis('equal')
        plt.axis('off')
        plt.savefig('koch_snowflake.png', dpi=300, bbox_inches='tight')
        plt.show()
        
    elif choice == "5":
        dragon = FractalModels.dragon_curve(iterations=14)
        plt.figure(figsize=(10, 10))
        plt.plot(dragon[:, 0], dragon[:, 1], 'r-', linewidth=0.5)
        plt.title('Dragon Curve', fontweight='bold', fontsize=14)
        plt.axis('equal')
        plt.axis('off')
        plt.savefig('dragon_curve.png', dpi=300, bbox_inches='tight')
        plt.show()
        
    elif choice == "6":
        fern = FractalModels.barnsley_fern(num_points=100000)
        plt.figure(figsize=(8, 12))
        plt.scatter(fern[:, 0], fern[:, 1], s=0.1, c='green', alpha=0.5)
        plt.title('Barnsley Fern', fontweight='bold', fontsize=14)
        plt.axis('equal')
        plt.axis('off')
        plt.savefig('barnsley_fern.png', dpi=300, bbox_inches='tight')
        plt.show()
        
    elif choice == "7":
        levy = FractalModels.levy_c_curve(iterations=14)
        plt.figure(figsize=(10, 10))
        plt.plot(levy[:, 0], levy[:, 1], 'm-', linewidth=0.5)
        plt.title('Levy C Curve', fontweight='bold', fontsize=14)
        plt.axis('equal')
        plt.axis('off')
        plt.savefig('levy_curve.png', dpi=300, bbox_inches='tight')
        plt.show()
        
    elif choice == "0":
        print("\n✓ Exit")
        return
        
    else:  # Default: show all
        visualize_all_fractals()

if __name__ == "__main__":
    try:
        interactive_menu()
        print("\n✓ Program selesai!")
    except KeyboardInterrupt:
        print("\n\n✓ Program dihentikan oleh user")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
