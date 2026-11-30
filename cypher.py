

print("random password generator")

import random
import os   
password = ""

os.system("color 2f")


password_list=[]    

letters = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j",
           "k", "l", "m", "n", "o", "p", "q", "r", "s", "t",
           "u", "v", "w", "x", "y", "z"]

numbers = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

symbols = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")",
           "-", "_", "=", "+", "[", "]", "{", "}", ";", ":",
           ",", ".", "?", "/"]

ch1 =int(input("how many letters do you want to use "))
ch2 =int(input("how many numbers do you want to use" ))
ch3= int(input("how many symbols do you want to do use" ))  
    




for char in range (0,ch1) :
    password_list.append (random.choice(letters))

for char in range (0,ch2):
    password_list.append  (random.choice(numbers))

for char in range (0,ch3):
    password_list.append (random.choice(symbols))

# Bu kod parçası, bir şifre oluşturucu programında 
# password_list adlı listeye istenen sayıda rastgele karakter
#  ekleme işlemini yapıyor.

# 1. Bölüm (ch1 döngüsü): ch1 değişkeninin değeri kadar döngü kurar
#  ve letters (harfler) listesinden rastgele harfler seçerek
#  password_list'in sonuna ekler (append).

# 2. Bölüm (ch2 döngüsü): ch2 değişkeninin değeri kadar döngü kurar
#  ve numbers (rakamlar) listesinden rastgele rakamlar seçerek 
# listeye ekler.

# 3. Bölüm (ch3 döngüsü): ch3 değişkeninin değeri kadar döngü kurar
#  ve symbols (semboller) listesinden rastgele semboller seçerek 
# listeye ekler.

# Sonuç olarak elinizde; sırasıyla ch1 adet harf,
#  ch2 adet rakam ve ch3 adet sembol barındıran bir liste oluşur.


# for char in range(...) yapısı, Python'da bir işlemi belirli
#  bir sayıda tekrarlamak (döngü kurmak) için kullanılır.
# Bu yapıyı kelime kelime bölersek:

# for: Döngüyü başlatan anahtar kelimedir.
# char: Döngü her çalıştığında sıradaki sayıyı geçici olarak tutan
#  bir değişkendir. İsmi tamamen keyfidir; bunun yerine i, x veya 
# sayi de yazabilirsiniz (sizin kodunuzda 
# İngilizce "character" kelimesinin kısaltması olarak kullanılmış).
# in: Değişkenin, belirtilen aralığın "içinde" sırayla
#  ilerlemesini sağlar.

# range(...): Bir sayı dizisi oluşturur. 
# Örneğin range(0, 3) ifadesi 0, 1 ve 2 sayılarını üretir ve
#  bu da altındaki işlemin tam 3 kere tekrar edileceği 
# anlamına gelir.

# Özetle, kodunuzdaki for char in range(0, ch1): 
# satırı Python'a doğrudan şu emri verir: "İçine yazdığım
#  işlemi ch1 değişkeninin değeri kadar tekrarla."
#  Bu sayede şifrenize istediğiniz sayı kadar rastgele
#  harf eklenmiş olur.



print(password_list)

random.shuffle(password_list)

print(password_list)

for char in password_list :
    password += char
# bu kısım olmazsa (for char in password_list: döngüsü) olmazsa
#  elinizdeki karakterler tek bir şifre metnine (string)
#  dönüştürülmez ve liste formatında kalır.




print(f" Your password is : {password} ")

# Bu aşamanın temel görevi, önceki adımlarda oluşturulup 
# birleştirilen nihai şifreyi kullanıcıya ekranda düzenli 
# bir mesaj olarak göstermektir.Teknik Detayları ve Çalışma 
# Mantığıf"..." (f-string Kullanımı):Metnin tırnak işaretinden 
# hemen önceki f harfi, Python'da f-string (formatted string literal)
# yapısını başlatır. f-string, metinlerin içine
# değişkenleri doğrudan ve kolayca gömmeyi sağlar.{password}
# (Süslü Parantez):f-string içinde süslü parantez {} kullandığınızda 
# Python, o parantezin yerine parantez içindeki değişkenin değerini
# koyar.Örneğin password değişkeninin değeri "aB1!" ise, {password}
# ifadesi anında "aB1!" metnine dönüşür.print() Fonksiyonu:
# Oluşturulan " Your password is : aB1! " metnini ekrana (konsola)
# bastırır.5. Aşama Olmazsa Ne Olur?Kodunuz arka planda çalışır, 
# şifreyi karıştırır ve birleştirip password değişkenine kaydeder.
# Ancak print() komutu çalışmadığı için ekranda hiçbir çıktı görünmez
# ; şifre üretilmiş olur ama siz ne olduğunu göremezsiniz.

