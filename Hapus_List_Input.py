masukan_list=input("Masukan List:").split(',')
hapus_item=input("Masukan item yang akan di hapus:")

if hapus_item in masukan_list:
    masukan_list.remove(hapus_item)
    print("List setelah dihapus:", masukan_list)
else:
    print("Item tidak ditemukan dalam list.")