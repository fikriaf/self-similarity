import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import time

class ChaosGame:
    """
    Chaos Game untuk menghasilkan fraktal self-similar
    """
    
    def __init__(self, num_vertices=3, jump_ratio=0.5):
        """
        Parameters:
        - num_vertices: jumlah titik vertices (3=triangle, 4=square, 5=pentagon, dll)
        - jump_ratio: rasio lompatan ke vertex (0.5 untuk Sierpinski)
        """
        self.num_vertices = num_vertices
        self.jump_ratio = jump_ratio
        self.vertices = self._generate_vertices()
        self.points = []
        self.current_point = None
        
    def _generate_vertices(self):
        """Generate vertices dalam bentuk polygon regular"""
        angles = np.linspace(0, 2 * np.pi, self.num_vertices, endpoint=False)
        vertices = np.column_stack([np.cos(angles), np.sin(angles)])
        return vertices
    
    def initialize(self):
        """Initialize dengan titik random"""
        self.current_point = np.random.rand(2) * 2 - 1
        self.points = [self.current_point.copy()]
    
    def step(self, num_steps=1, print_values=True):
        """Lakukan iterasi chaos game"""
        new_points = []
        for i in range(num_steps):
            # Pilih vertex random (seperti lempar dadu)
            vertex_idx = np.random.randint(0, self.num_vertices)
            dice_number = vertex_idx + 1  # Konversi ke angka dadu (1-based)
            target_vertex = self.vertices[vertex_idx]
            
            old_point = self.current_point.copy()
            
            # Lompat ke arah vertex dengan rasio tertentu
            self.current_point = (self.current_point + 
                                 self.jump_ratio * (target_vertex - self.current_point))
            new_points.append(self.current_point.copy())
            
            if print_values:
                point_num = len(self.points) + i + 1
                print(f"Point {point_num:4d} | 🎲 Dadu: {dice_number} | "
                      f"Jump: ({old_point[0]:7.4f}, {old_point[1]:7.4f}) → "
                      f"({self.current_point[0]:7.4f}, {self.current_point[1]:7.4f})")
        
        self.points.extend(new_points)
        return new_points

def realtime_chaos_game(num_vertices=3, jump_ratio=0.5, 
                       points_per_frame=1, total_frames=10000):
    """
    Visualisasi realtime Chaos Game dengan self-similarity
    Titik muncul satu per satu atau beberapa per frame
    """
    print("="*80)
    print("CHAOS GAME - SELF-SIMILARITY VISUALIZATION")
    print("="*80)
    print(f"\nKonfigurasi:")
    print(f"  Vertices: {num_vertices}")
    print(f"  Jump Ratio: {jump_ratio}")
    print(f"  Points per frame: {points_per_frame}")
    print(f"  Total frames: {total_frames}")
    print(f"  Total points: {points_per_frame * total_frames:,}")
    print(f"\nTekan Ctrl+C untuk menghentikan\n")
    print("="*80)
    print("RANDOM VALUES:")
    print("="*80)
    
    # Initialize chaos game
    game = ChaosGame(num_vertices=num_vertices, jump_ratio=jump_ratio)
    game.initialize()
    
    # Setup figure
    fig = plt.figure(figsize=(16, 8))
    gs = fig.add_gridspec(2, 3, hspace=0.3, wspace=0.3)
    
    # Main chaos game plot
    ax_main = fig.add_subplot(gs[:, :2])
    ax_main.set_xlim(-1.2, 1.2)
    ax_main.set_ylim(-1.2, 1.2)
    ax_main.set_aspect('equal')
    ax_main.set_title('Chaos Game - Self-Similar Fractal', fontsize=14, fontweight='bold')
    ax_main.set_xlabel('X')
    ax_main.set_ylabel('Y')
    ax_main.grid(True, alpha=0.2)
    
    # Plot vertices
    vertices = game.vertices
    ax_main.scatter(vertices[:, 0], vertices[:, 1], 
                   c='red', s=200, marker='*', zorder=5, 
                   label='Vertices', edgecolors='black', linewidths=2)
    
    # Scatter plot untuk points (titik lebih besar agar terlihat muncul satu-satu)
    scatter = ax_main.scatter([], [], c='blue', s=2, alpha=0.6)
    
    # Zoom views untuk menunjukkan self-similarity
    ax_zoom1 = fig.add_subplot(gs[0, 2])
    ax_zoom1.set_title('Zoom 1 (Self-Similar)', fontsize=10, fontweight='bold')
    ax_zoom1.set_aspect('equal')
    ax_zoom1.grid(True, alpha=0.2)
    scatter_zoom1 = ax_zoom1.scatter([], [], c='green', s=3, alpha=0.7)
    
    ax_zoom2 = fig.add_subplot(gs[1, 2])
    ax_zoom2.set_title('Zoom 2 (Self-Similar)', fontsize=10, fontweight='bold')
    ax_zoom2.set_aspect('equal')
    ax_zoom2.grid(True, alpha=0.2)
    scatter_zoom2 = ax_zoom2.scatter([], [], c='purple', s=3, alpha=0.7)
    
    # Info text
    info_text = fig.text(0.5, 0.95, '', ha='center', fontsize=11, fontweight='bold')
    
    # Zoom regions
    zoom1_center = np.array([0.5, 0.5])
    zoom1_size = 0.3
    zoom2_center = np.array([-0.3, 0.3])
    zoom2_size = 0.2
    
    # Rectangle untuk menunjukkan zoom area
    from matplotlib.patches import Rectangle
    rect1 = Rectangle((zoom1_center[0] - zoom1_size/2, zoom1_center[1] - zoom1_size/2),
                     zoom1_size, zoom1_size, linewidth=2, 
                     edgecolor='green', facecolor='none', linestyle='--')
    rect2 = Rectangle((zoom2_center[0] - zoom2_size/2, zoom2_center[1] - zoom2_size/2),
                     zoom2_size, zoom2_size, linewidth=2,
                     edgecolor='purple', facecolor='none', linestyle='--')
    ax_main.add_patch(rect1)
    ax_main.add_patch(rect2)
    
    def update(frame):
        # Generate new points (print values otomatis)
        game.step(points_per_frame, print_values=True)
        
        # Get all points
        points_array = np.array(game.points)
        
        # Update main scatter
        scatter.set_offsets(points_array)
        
        # Update zoom 1
        mask1 = ((points_array[:, 0] >= zoom1_center[0] - zoom1_size/2) &
                (points_array[:, 0] <= zoom1_center[0] + zoom1_size/2) &
                (points_array[:, 1] >= zoom1_center[1] - zoom1_size/2) &
                (points_array[:, 1] <= zoom1_center[1] + zoom1_size/2))
        zoom1_points = points_array[mask1]
        if len(zoom1_points) > 0:
            scatter_zoom1.set_offsets(zoom1_points)
            ax_zoom1.set_xlim(zoom1_center[0] - zoom1_size/2, zoom1_center[0] + zoom1_size/2)
            ax_zoom1.set_ylim(zoom1_center[1] - zoom1_size/2, zoom1_center[1] + zoom1_size/2)
        
        # Update zoom 2
        mask2 = ((points_array[:, 0] >= zoom2_center[0] - zoom2_size/2) &
                (points_array[:, 0] <= zoom2_center[0] + zoom2_size/2) &
                (points_array[:, 1] >= zoom2_center[1] - zoom2_size/2) &
                (points_array[:, 1] <= zoom2_center[1] + zoom2_size/2))
        zoom2_points = points_array[mask2]
        if len(zoom2_points) > 0:
            scatter_zoom2.set_offsets(zoom2_points)
            ax_zoom2.set_xlim(zoom2_center[0] - zoom2_size/2, zoom2_center[0] + zoom2_size/2)
            ax_zoom2.set_ylim(zoom2_center[1] - zoom2_size/2, zoom2_center[1] + zoom2_size/2)
        
        # Update info
        total_points = len(game.points)
        info_text.set_text(f'Frame: {frame + 1}/{total_frames} | Total Points: {total_points:,} | '
                          f'Vertices: {num_vertices} | Jump Ratio: {jump_ratio}')
    
    # Create animation (interval kecil untuk smooth realtime)
    anim = FuncAnimation(fig, update, frames=total_frames,
                        interval=1, blit=False, repeat=False)
    
    ax_main.legend(loc='upper right')
    plt.show()
    
    # Save final result
    print(f"\n✓ Total points generated: {len(game.points):,}")
    print("✓ Saving final fractal...")
    
    fig_final, ax_final = plt.subplots(figsize=(10, 10))
    points_array = np.array(game.points)
    ax_final.scatter(points_array[:, 0], points_array[:, 1], 
                    c='blue', s=0.5, alpha=0.5)
    ax_final.scatter(vertices[:, 0], vertices[:, 1],
                    c='red', s=300, marker='*', zorder=5,
                    edgecolors='black', linewidths=2)
    ax_final.set_xlim(-1.2, 1.2)
    ax_final.set_ylim(-1.2, 1.2)
    ax_final.set_aspect('equal')
    ax_final.set_title(f'Chaos Game Fractal (Self-Similar)\n{len(game.points):,} points', 
                      fontsize=14, fontweight='bold')
    ax_final.grid(True, alpha=0.2)
    plt.savefig('chaos_game_fractal.png', dpi=300, bbox_inches='tight')
    print("✓ Saved as 'chaos_game_fractal.png'")
    
    return game, anim

def static_chaos_game(num_vertices=3, jump_ratio=0.5, num_points=50000):
    """
    Generate chaos game static dengan banyak points
    """
    print("="*60)
    print("CHAOS GAME - STATIC MODE")
    print("="*60)
    
    game = ChaosGame(num_vertices=num_vertices, jump_ratio=jump_ratio)
    game.initialize()
    
    print(f"\nGenerating {num_points:,} points...")
    game.step(num_points)
    
    points_array = np.array(game.points)
    vertices = game.vertices
    
    # Create visualization
    fig, axes = plt.subplots(1, 2, figsize=(16, 8))
    
    # Full view
    axes[0].scatter(points_array[:, 0], points_array[:, 1],
                   c='blue', s=0.5, alpha=0.5)
    axes[0].scatter(vertices[:, 0], vertices[:, 1],
                   c='red', s=300, marker='*', zorder=5,
                   edgecolors='black', linewidths=2, label='Vertices')
    axes[0].set_xlim(-1.2, 1.2)
    axes[0].set_ylim(-1.2, 1.2)
    axes[0].set_aspect('equal')
    axes[0].set_title(f'Chaos Game Fractal\n{len(points_array):,} points', 
                     fontsize=12, fontweight='bold')
    axes[0].grid(True, alpha=0.2)
    axes[0].legend()
    
    # Zoomed view untuk menunjukkan self-similarity
    zoom_center = np.array([0.5, 0.5])
    zoom_size = 0.4
    mask = ((points_array[:, 0] >= zoom_center[0] - zoom_size/2) &
            (points_array[:, 0] <= zoom_center[0] + zoom_size/2) &
            (points_array[:, 1] >= zoom_center[1] - zoom_size/2) &
            (points_array[:, 1] <= zoom_center[1] + zoom_size/2))
    zoom_points = points_array[mask]
    
    axes[1].scatter(zoom_points[:, 0], zoom_points[:, 1],
                   c='green', s=1, alpha=0.6)
    axes[1].set_xlim(zoom_center[0] - zoom_size/2, zoom_center[0] + zoom_size/2)
    axes[1].set_ylim(zoom_center[1] - zoom_size/2, zoom_center[1] + zoom_size/2)
    axes[1].set_aspect('equal')
    axes[1].set_title(f'Zoomed View (Self-Similar Pattern)\n{len(zoom_points):,} points',
                     fontsize=12, fontweight='bold')
    axes[1].grid(True, alpha=0.2)
    
    plt.tight_layout()
    plt.savefig('chaos_game_static.png', dpi=300, bbox_inches='tight')
    print("✓ Saved as 'chaos_game_static.png'")
    plt.show()
    
    return game

if __name__ == "__main__":
    print("\n" + "="*60)
    print("CHAOS GAME - SELF-SIMILARITY SIMULATOR")
    print("="*60)
    print("\nChaos Game menghasilkan fraktal self-similar seperti:")
    print("  - Sierpinski Triangle (3 vertices, ratio 0.5)")
    print("  - Sierpinski Carpet (4 vertices, ratio 0.5)")
    print("  - Pentagon Fractal (5 vertices, ratio 0.5)")
    print("\nVertex dipilih seperti lempar dadu:")
    print("  - 3 vertices → Dadu 1, 2, 3")
    print("  - 4 vertices → Dadu 1, 2, 3, 4")
    print("  - 6 vertices → Dadu 1, 2, 3, 4, 5, 6")
    print("\n" + "="*60)
    
    try:
        print("\nPilih mode:")
        print("1. Realtime - Animasi pembentukan fraktal")
        print("2. Static - Generate langsung dengan banyak points")
        
        mode = input("\nPilih mode (1/2) [default: 1]: ").strip()
        
        print("\nPilih bentuk:")
        print("3. Triangle (Sierpinski Triangle)")
        print("4. Square")
        print("5. Pentagon")
        print("6. Hexagon")
        
        vertices = input("Jumlah vertices (3-6) [default: 3]: ").strip()
        num_vertices = int(vertices) if vertices else 3
        
        ratio = input("Jump ratio (0.0-1.0) [default: 0.5]: ").strip()
        jump_ratio = float(ratio) if ratio else 0.5
        
        print("\n" + "="*60)
        
        if mode == "2":
            # Static mode
            points = input("Jumlah points [default: 50000]: ").strip()
            num_points = int(points) if points else 50000
            static_chaos_game(num_vertices=num_vertices, 
                            jump_ratio=jump_ratio,
                            num_points=num_points)
        else:
            # Realtime mode
            points = input("Total points [default: 10000]: ").strip()
            total_points = int(points) if points else 10000
            
            speed = input("Points per frame (1=lambat, 10=cepat) [default: 1]: ").strip()
            points_per_frame = int(speed) if speed else 1
            
            total_frames = total_points // points_per_frame
            
            realtime_chaos_game(num_vertices=num_vertices,
                              jump_ratio=jump_ratio,
                              points_per_frame=points_per_frame,
                              total_frames=total_frames)
        
        print("\n✓ Simulasi selesai!")
        
    except KeyboardInterrupt:
        print("\n\n✓ Program dihentikan oleh user")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
