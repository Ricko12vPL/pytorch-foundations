# day1.py -- podstawowe tensory i porownanie CPU vs GPU
import torch
import time

print("PyTorch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
if torch.cuda.is_available():
    try:
        print("GPU:", torch.cuda.get_device_name(0))
    except Exception as e:
        print("Couldn't read GPU name:", e)

# 1. Tworzenie tensorów i podstawowe info
a = torch.tensor([1, 2, 3], dtype=torch.int64)
b = torch.tensor([[1.0, 2.0, 3.0]], dtype=torch.float32)
c = torch.zeros((2,3))
d = torch.ones((3,1))

print("a:", a, "shape:", a.shape, "dtype:", a.dtype)
print("b:", b, "shape:", b.shape, "dtype:", b.dtype)
print("c shape:", c.shape, "d shape:", d.shape)

# 2. Broadcasting (b + d : b (1,3) + d (3,1) -> (3,3))
B = b + d
print("Broadcast result shape (b + d):", B.shape)
print("Broadcast result:\n", B)

# 3. Reshape / view / transpose
x = torch.arange(12)
x2 = x.view(3,4)   # reshape
print("x2 shape:", x2.shape)
print("x2 transpose shape:", x2.t().shape)

# 4. Indexing / slicing / in-place op
x2[0,0] = 99
print("x2 after in-place change:\n", x2)

# 5. Concat / stack
cat = torch.cat([x2, x2], dim=0)
stack = torch.stack([x2, x2], dim=0)
print("cat shape:", cat.shape, "stack shape:", stack.shape)

# 6. Proste mnożenie macierzy CPU vs GPU (pomiar czasu)
A_cpu = torch.rand(1024, 1024)
start = time.time()
_ = torch.matmul(A_cpu, A_cpu)
cpu_time = time.time() - start

gpu_time = None
if torch.cuda.is_available():
    A_gpu = A_cpu.to("cuda")
    torch.cuda.synchronize()
    start = time.time()
    _ = torch.matmul(A_gpu, A_gpu)
    torch.cuda.synchronize()
    gpu_time = time.time() - start

print(f"CPU matmul time: {cpu_time:.4f}s")
print(f"GPU matmul time: {gpu_time:.4f}s" if gpu_time is not None else "GPU not available")

# 7. Krótki sanity check: czy wynik na GPU po przeniesieniu z powrotem zgadza się z CPU (dla mniejszych macierzy)
M = torch.rand(64,64)
res_cpu = torch.matmul(M, M)
if torch.cuda.is_available():
    res_gpu = torch.matmul(M.to("cuda"), M.to("cuda")).to("cpu")
    print("Max diff CPU vs GPU:", (res_cpu - res_gpu).abs().max().item())
else:
    print("Skipped CPU vs GPU numeric check (no GPU).")
