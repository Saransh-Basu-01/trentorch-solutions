__global__ void vector_add(const float* A, const float* B, float* C, int N) {
    // TODO: compute this thread's global index, guard it, and add one pair.
    int i=blockIdx.x * blockDim.x +threadIdx.x;
    if (i<N) C[i]=A[i]+B[i]
}
