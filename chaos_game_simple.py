import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

class ChaosGame:
    def __init__(self, num_vertices=3, jump_ratio=0.5):
        self.num_vertices = num_vertices
        self.jump_ratio = jump_ratio
        self.vertices = self._generate_vertices()
        self.current_point = np.random.rand(2) * 2 - 1
        self.x_data = [self.current_point[0]]
        self.y_data = [self.current_point[1]]
        
    def _generate_vertices(self):
        angles = np.linspace(0, 2 * np.pi, self.num_vertices, endpoint=False)
        return np.column_stack([np.cos(angles), np.sin(angles)])
    
    def next_point(self):
        """Generate titik berikutnya"""
        # Generate random vertex index (seperti dadu: 1, 2, 3, ...)
        vertex_idx = np.random.randint(0, self.num_vertices)
        dice_number = vertex_idx + 1  # Konversi ke angka dadu (1-based)
        target = self.vertices[vertex_idx]
        
        # Calculate new point
        old_point = self.current_point.copy()
        self.current_point = (self.current_point + 
                             self.jump_ratio * (target - self.current_point))
        
        self.x_data.append(self.current_point[0])
        self.y_data.append(self.current_point[1])
        
        # Print random values (pakai angka dadu)
        print(f"🎲 Dadu: {dice_number} (Vertex {dice_number}) → "
              f"Jump from ({old_point[0]:7.4f}, {old_point[1]:7.4f}) to "
              f"({self.current_point[0]:7.4f}, {self.current_point[1]:7.4f})")
        
        return self.current_point

def animate_chaos_game(num_vertices=3, jump_ratio=0.5, total_points=10000):
    """
    Animasi Chaos Game - titik muncul satu per satu
    """
    print("="*80)
    print("CHAOS GAME - REALTIME (Titik per Titik)")
    print("="*80)
    print(f"\nKonfigurasi:")
    print(f"  Vertices: {num_vertices}")
    print(f"  Jump Ratio: {jump_ratio}")
    print(f"  Total Points: {total_points:,}")
    print(f"\nAnimasi dimulai... Tekan Ctrl+C untuk stop\n")
    print("="*80)
    print("RANDOM VALUES:")
    print("="*80)
    
    game = ChaosGame(num_vertices, jump_ratio)
    
    # Setup plot
    fig, ax = plt.subplots(figsize=(10, 10))
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.2)
    
    # Plot vertices
    vertices = game.vertices
    ax.scatter(vertices[:, 0], vertices[:, 1], 
              c='red', s=300, marker='*', zorder=5,
              edgecolors='black', linewidths=2, label='Vertices')
    
    # Scatter untuk points yang sudah ada
    scatter = ax.scatter([], [], c='blue', s=1, alpha=0.5)
    
    # Point terakhir (highlight)
    current_point, = ax.plot([], [], 'go', markersize=8, alpha=0.8, label='Current Point')
    
    # Title dengan counter
    title = ax.set_title('', fontsize=12, fontweight='bold')
    
    ax.legend(loc='upper right')
    
    def init():
        scatter.set_offsets(np.c_[game.x_data, game.y_data])
        current_point.set_data([], [])
    
    def update(frame):
        # Generate titik baru (akan print random values otomatis)
        new_point = game.next_point()
        
        # Update semua points
        scatter.set_offsets(np.c_[game.x_data, game.y_data])
        
        # Update current point (highlight)
        current_point.set_data([new_point[0]], [new_point[1]])
        
        # Update title
        title.set_text(f'Chaos Game - Self-Similar Fractal\n'
                      f'Points: {len(game.x_data):,} / {total_points:,}')
    
    # Animasi dengan interval sangat kecil untuk smooth
    anim = FuncAnimation(fig, update, frames=total_points,
                        init_func=init, interval=1, blit=False, repeat=False)
    
    plt.tight_layout()
    plt.show()
    
    print(f"\n✓ Selesai! Total points: {len(game.x_data):,}")
    
    # Save hasil akhir
    fig_final, ax_final = plt.subplots(figsize=(10, 10))
    ax_final.scatter(game.x_data, game.y_data, c='blue', s=0.5, alpha=0.5)
    ax_final.scatter(vertices[:, 0], vertices[:, 1],
                    c='red', s=300, marker='*', zorder=5,
                    edgecolors='black', linewidths=2)
    ax_final.set_xlim(-1.2, 1.2)
    ax_final.set_ylim(-1.2, 1.2)
    ax_final.set_aspect('equal')
    ax_final.set_title(f'Chaos Game Fractal\n{len(game.x_data):,} points',
                      fontsize=14, fontweight='bold')
    ax_final.grid(True, alpha=0.2)
    plt.savefig('chaos_game_result.png', dpi=300, bbox_inches='tight')
    print("✓ Saved as 'chaos_game_result.png'")
    
    return game

if __name__ == "__main__":
    print("\n" + "="*60)
    print("CHAOS GAME - SELF-SIMILARITY (SIMPLE VERSION)")
    print("="*60)
    print("\nFraktal yang bisa dibuat:")
    print("  3 vertices, ratio 0.5 → Sierpinski Triangle")
    print("  4 vertices, ratio 0.5 → Sierpinski Carpet")
    print("  5 vertices, ratio 0.5 → Pentagon Fractal")
    print("  6 vertices, ratio 0.5 → Hexagon Fractal")
    print("\nVertex dipilih seperti lempar dadu:")
    print("  - 3 vertices → Dadu 1, 2, 3")
    print("  - 4 vertices → Dadu 1, 2, 3, 4")
    print("  - 6 vertices → Dadu 1, 2, 3, 4, 5, 6")
    print("\n" + "="*60)
    
    try:
        vertices = input("\nJumlah vertices (3-6) [default: 3]: ").strip()
        num_vertices = int(vertices) if vertices else 3
        
        ratio = input("Jump ratio (0.0-1.0) [default: 0.5]: ").strip()
        jump_ratio = float(ratio) if ratio else 0.5
        
        points = input("Total points [default: 10000]: ").strip()
        total_points = int(points) if points else 10000
        
        print("\n" + "="*80)
        
        animate_chaos_game(num_vertices=num_vertices,
                          jump_ratio=jump_ratio,
                          total_points=total_points)
        
        print("\n✓ Program selesai!")
        
    except KeyboardInterrupt:
        print("\n\n✓ Dihentikan oleh user")
    except Exception as e:
        print(f"\n✗ Error: {e}")
