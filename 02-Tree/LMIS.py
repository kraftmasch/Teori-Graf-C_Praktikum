def cari_lmis(arr):
  n = len(arr)
  dp = [1] * n
  prev = [-1] * n

  for i in range(1, n):
    for j in range(i):
      if arr[j] < arr[i] and dp[j] + 1 > dp[i]:
        dp[i] = dp[j] + 1
        prev[i] = j

  max_panjang = max(dp)
  indeks_akhir = dp.index(max_panjang)

  subsekuens = []
  curr = indeks_akhir
  while curr != -1:
    subsekuens.append(arr[curr])
    curr = prev[curr]

  subsekuens.reverse()  
  return max_panjang, subsekuens


data_input = input(
    "Masukkan deret angka (pisahkan spasi, Enter untuk contoh): "
).strip()
if data_input:
  angka = list(map(int, data_input.split()))
else:
  angka = [10, 22, 9, 33, 21, 50, 41, 60]

panjang, hasil = cari_lmis(angka)
print(f"Deret Awal  : {angka}")
print(f"Panjang LMIS: {panjang}")
print(f"Subsekuens  : {hasil}")