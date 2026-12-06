import qrcode

url="https://csjmu.ac.in/"

img_path="C:\\Users\\MUDIT KUMAR\\OneDrive\\Desktop\\Python Projects\\generated_qr.png"

generated_qr = qrcode.make(url)

generated_qr.save(img_path )
