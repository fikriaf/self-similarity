import numpy as np
import matplotlib.pyplot as plt
from collections import Counter
import time

class RandomFractalAnalyzer:
    """
    Analisis pola fractal dari library random
    """
    
    def __init__(self, num_samples=10000):
        self.num_samples = num_samples
        self.random_sequence = []
        
    def generate_random_sequence(self, min_val=1, max_val=6):
        """Generate sequence random (seperti lempar dadu)"""
        print(f"\n🎲 Generating {self.num_samples:,} random numbers ({min_val}-{max_val})...")
        self.random_sequence = [np.random.randint(min_val, max_val + 1) 
                               for _ in range(self.num_samples)]
        print(f"✓ Generated!")
        return self.random_sequence
    
    def analyze_distribution(self):
        """Analisis distribusi random numbers"""
        counter = Counter(self.random_sequence)
        
        print("\n" + "="*60)
        print("DISTRIBUSI RANDOM NUMBERS")
        print("="*60)
        
        total = len(self.random_sequence)
        for num in sorted(counter.keys()):
            count = counter[num]
            percentage = (count / total) * 100
            bar = "█" * int(percentage / 2)
            print(f"Angka {num}: {count:5d} ({percentage:5.2f}%) {bar}")
        
        print("="*60)
        
        return counter
    
    def find_patterns(self, pattern_length=3):
        """Cari pola berulang dalam sequence"""
        print(f"\n🔍 Mencari pola berulang (panjang {pattern_length})...")
        
        patterns = {}
        for i in range(len(self.random_sequence) - pattern_length + 1):
            pattern = tuple(self.random_sequence[i:i+pattern_length])
            patterns[pattern] = patterns.get(pattern, 0) + 1
        
        # Sort by frequency
        sorted_patterns = sorted(patterns.items(), key=lambda x: x[1], reverse=True)
        
        print("\n" + "="*60)
        print(f"TOP 10 POLA BERULANG (Panjang {pattern_length})")
        print("="*60)
        
        for i, (pattern, count) in enumerate(sorted_patterns[:10], 1):
            pattern_str = "-".join(map(str, pattern))
            print(f"{i:2d}. Pattern [{pattern_str}]: muncul {count:4d}x")
        
        return patterns
    
    def fractal_dimension_analysis(self):
        """
        Analisis dimensi fractal dari sequence random
        Menggunakan box-counting method
        """
        print("\n📊 Analisis Dimensi Fractal...")
        
        # Convert sequence ke 2D points
        points = []
        for i in range(len(self.random_sequence) - 1):
            x = self.random_sequence[i]
            y = self.random_sequence[i + 1]
            points.append((x, y))
        
        # Box counting untuk berbagai ukuran box
        box_sizes = [1, 2, 3, 4, 5, 6]
        box_counts = []
        
        for box_size in box_sizes:
            boxes = set()
            for x, y in points:
                box_x = x // box_size
                box_y = y // box_size
                boxes.add((box_x, box_y))
            box_counts.append(len(boxes))
        
        # Hitung fractal dimension
        log_sizes = np.log(1 / np.array(box_sizes))
        log_counts = np.log(box_counts)
        
        # Linear regression
        coeffs = np.polyfit(log_sizes, log_counts, 1)
        fractal_dim = coeffs[0]
        
        print(f"\n✓ Estimasi Dimensi Fractal: {fractal_dim:.4f}")
        print(f"  (Nilai 2.0 = benar-benar random, <2.0 = ada pola)")
        
        return fractal_dim, box_sizes, box_counts
    
    def self_similarity_test(self):
        """
        Test self-similarity: apakah bagian kecil mirip dengan keseluruhan?
        """
        print("\n🔬 Test Self-Similarity...")
        
        # Bagi sequence jadi beberapa bagian
        num_parts = 10
        part_size = len(self.random_sequence) // num_parts
        
        # Hitung distribusi untuk keseluruhan
        full_counter = Counter(self.random_sequence)
        full_dist = {k: v/len(self.random_sequence) for k, v in full_counter.items()}
        
        # Hitung distribusi untuk setiap bagian
        similarities = []
        for i in range(num_parts):
            start = i * part_size
            end = start + part_size
            part = self.random_sequence[start:end]
            part_counter = Counter(part)
            part_dist = {k: v/len(part) for k, v in part_counter.items()}
            
            # Hitung similarity (menggunakan cosine similarity)
            similarity = self._cosine_similarity(full_dist, part_dist)
            similarities.append(similarity)
        
        avg_similarity = np.mean(similarities)
        std_similarity = np.std(similarities)
        
        print(f"\n✓ Average Self-Similarity: {avg_similarity:.4f}")
        print(f"  Standard Deviation: {std_similarity:.4f}")
        print(f"  (Nilai ~1.0 = self-similar, <0.9 = tidak self-similar)")
        
        return similarities
    
    def _cosine_similarity(self, dist1, dist2):
        """Hitung cosine similarity antara dua distribusi"""
        all_keys = set(dist1.keys()) | set(dist2.keys())
        vec1 = [dist1.get(k, 0) for k in all_keys]
        vec2 = [dist2.get(k, 0) for k in all_keys]
        
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        norm1 = np.sqrt(sum(a * a for a in vec1))
        norm2 = np.sqrt(sum(b * b for b in vec2))
        
        if norm1 == 0 or norm2 == 0:
            return 0
        
        return dot_product / (norm1 * norm2)
    
    def visualize_patterns(self):
        """Visualisasi pola dari random sequence"""
        fig, axes = plt.subplots(2, 3, figsize=(16, 10))
        
        # 1. Time series
        axes[0, 0].plot(self.random_sequence[:500], linewidth=0.5, alpha=0.7)
        axes[0, 0].set_title('Random Sequence (First 500)', fontweight='bold')
        axes[0, 0].set_xlabel('Index')
        axes[0, 0].set_ylabel('Value')
        axes[0, 0].grid(True, alpha=0.3)
        
        # 2. Distribution histogram
        axes[0, 1].hist(self.random_sequence, bins=20, edgecolor='black', alpha=0.7)
        axes[0, 1].set_title('Distribution', fontweight='bold')
        axes[0, 1].set_xlabel('Value')
        axes[0, 1].set_ylabel('Frequency')
        axes[0, 1].grid(True, alpha=0.3)
        
        # 3. 2D Phase space (x[i] vs x[i+1])
        x = self.random_sequence[:-1]
        y = self.random_sequence[1:]
        axes[0, 2].scatter(x, y, s=1, alpha=0.3)
        axes[0, 2].set_title('Phase Space (x[i] vs x[i+1])', fontweight='bold')
        axes[0, 2].set_xlabel('x[i]')
        axes[0, 2].set_ylabel('x[i+1]')
        axes[0, 2].grid(True, alpha=0.3)
        
        # 4. Autocorrelation
        max_lag = 100
        autocorr = [np.corrcoef(self.random_sequence[:-lag], 
                               self.random_sequence[lag:])[0, 1] 
                   if lag > 0 else 1.0 
                   for lag in range(max_lag)]
        axes[1, 0].plot(autocorr, linewidth=2)
        axes[1, 0].axhline(y=0, color='r', linestyle='--', alpha=0.5)
        axes[1, 0].set_title('Autocorrelation', fontweight='bold')
        axes[1, 0].set_xlabel('Lag')
        axes[1, 0].set_ylabel('Correlation')
        axes[1, 0].grid(True, alpha=0.3)
        
        # 5. Running average (menunjukkan konvergensi)
        running_avg = np.cumsum(self.random_sequence) / np.arange(1, len(self.random_sequence) + 1)
        expected_avg = np.mean(self.random_sequence)
        axes[1, 1].plot(running_avg, linewidth=1, label='Running Average')
        axes[1, 1].axhline(y=expected_avg, color='r', linestyle='--', 
                          label=f'Expected: {expected_avg:.2f}')
        axes[1, 1].set_title('Running Average (Convergence)', fontweight='bold')
        axes[1, 1].set_xlabel('Sample Size')
        axes[1, 1].set_ylabel('Average')
        axes[1, 1].legend()
        axes[1, 1].grid(True, alpha=0.3)
        
        # 6. 3D Phase space (x[i], x[i+1], x[i+2])
        from mpl_toolkits.mplot3d import Axes3D
        ax3d = fig.add_subplot(2, 3, 6, projection='3d')
        x = self.random_sequence[:-2]
        y = self.random_sequence[1:-1]
        z = self.random_sequence[2:]
        ax3d.scatter(x[:1000], y[:1000], z[:1000], s=1, alpha=0.3)
        ax3d.set_title('3D Phase Space', fontweight='bold')
        ax3d.set_xlabel('x[i]')
        ax3d.set_ylabel('x[i+1]')
        ax3d.set_zlabel('x[i+2]')
        
        plt.tight_layout()
        plt.savefig('random_fractal_analysis.png', dpi=300, bbox_inches='tight')
        print("\n✓ Visualisasi disimpan sebagai 'random_fractal_analysis.png'")
        plt.show()

def main():
    print("="*60)
    print("ANALISIS POLA FRACTAL DARI LIBRARY RANDOM")
    print("="*60)
    print("\nProgram ini menganalisis apakah library random memiliki")
    print("pola fractal atau self-similarity tersembunyi.")
    
    try:
        # Input
        samples = input("\nJumlah sample [default: 10000]: ").strip()
        num_samples = int(samples) if samples else 10000
        
        min_val = input("Nilai minimum (seperti dadu) [default: 1]: ").strip()
        min_val = int(min_val) if min_val else 1
        
        max_val = input("Nilai maksimum (seperti dadu) [default: 6]: ").strip()
        max_val = int(max_val) if max_val else 6
        
        print("\n" + "="*60)
        
        # Create analyzer
        analyzer = RandomFractalAnalyzer(num_samples=num_samples)
        
        # Generate random sequence
        analyzer.generate_random_sequence(min_val, max_val)
        
        # Analisis
        print("\n🔬 Memulai analisis...")
        time.sleep(0.5)
        
        # 1. Distribusi
        analyzer.analyze_distribution()
        
        # 2. Pola berulang
        analyzer.find_patterns(pattern_length=3)
        analyzer.find_patterns(pattern_length=4)
        
        # 3. Dimensi fractal
        fractal_dim, _, _ = analyzer.fractal_dimension_analysis()
        
        # 4. Self-similarity
        similarities = analyzer.self_similarity_test()
        
        # Kesimpulan
        print("\n" + "="*60)
        print("KESIMPULAN")
        print("="*60)
        
        if fractal_dim > 1.8:
            print("✓ Random number generator bekerja dengan baik")
            print("  (Dimensi fractal mendekati 2.0)")
        else:
            print("⚠ Ada kemungkinan pola tersembunyi")
            print(f"  (Dimensi fractal: {fractal_dim:.4f} < 1.8)")
        
        avg_sim = np.mean(similarities)
        if avg_sim > 0.95:
            print("✓ Self-similarity tinggi (konsisten di semua bagian)")
        else:
            print("⚠ Self-similarity rendah (ada variasi antar bagian)")
        
        print("\n💡 Insight:")
        print("  Library random Python menggunakan Mersenne Twister,")
        print("  yang menghasilkan pseudo-random dengan periode sangat panjang.")
        print("  Meskipun deterministik, polanya sangat sulit diprediksi")
        print("  dan mendekati true randomness untuk aplikasi praktis.")
        
        print("="*60)
        
        # Visualisasi
        print("\n📊 Membuat visualisasi...")
        analyzer.visualize_patterns()
        
        print("\n✓ Analisis selesai!")
        
    except KeyboardInterrupt:
        print("\n\n✓ Program dihentikan oleh user")
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
