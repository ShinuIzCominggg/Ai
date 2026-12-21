import torch

x = torch.tensor([1,2,3,4,5,6])
print("Tensor: ", x)
print("Shape: ", x.shape)
print("Sum: ", x.sum())
print("Mean: ", x.float().mean())
random_tensor = torch.rand(3,3)
print("Random Tensor: ", random_tensor)