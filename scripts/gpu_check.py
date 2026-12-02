"""Quick check that PyTorch can run work on the AMD GPU."""
import time
import torch

assert torch.cuda.is_available(), "PyTorch can't see a GPU"
print("GPU:", torch.cuda.get_device_name(0))

size = 4096
a = torch.randn(size, size)
b = torch.randn(size, size)

start = time.perf_counter()
cpu_result = a @ b
cpu_time = time.perf_counter() - start

a_gpu, b_gpu = a.to("cuda"), b.to("cuda")
a_gpu @ b_gpu                      # warm-up run (first GPU call is slow)
torch.cuda.synchronize()
start = time.perf_counter()
gpu_result = a_gpu @ b_gpu
torch.cuda.synchronize()           # wait for the GPU to actually finish
gpu_time = time.perf_counter() - start

match = torch.allclose(cpu_result, gpu_result.cpu(), rtol=1e-3, atol=1e-3)
print(f"CPU: {cpu_time*1000:.1f} ms | GPU: {gpu_time*1000:.1f} ms | results match: {match}")