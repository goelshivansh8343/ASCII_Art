row=100
col=50
for i in range(col):
    for j in range(row):
        if(i==0):
            print(".",end="")
        elif(i==1):
            if(j>=0 and j<44):
                print(".",end="")
            elif(j>=44 and j<=45):
                print(":",end="")
            elif(j>45 and j<=47):
                print("*",end="")
            elif(j>=48 and j<=50):
                print("#",end="")
            elif(j>=51 and j<=53):
                print("*",end="")
            elif(j==54):
                print(":",end="")
            else:
                print(".",end="")
        
        elif(i==2): 
            if(j>=0 and j<40):
                print(".",end="")
            elif(j==40):
                print(":",end="")
            elif(j==41):
                print("*",end="")
            elif(j==42):
                print("#",end="")
            elif(j>=43 and j<=54):
                print("@",end="")
            elif(j>=55 and j<=59):
                print("#",end="")
            elif(j==60):
                print("*",end="")
            elif(j>=61 and j<=62):
                print(":",end="")
            else:
                print(".",end="")

        elif(i==3):
            if 0 <= j <= 36:
                print(".",end="")
            elif j == 37:
                print(":", end="")
            elif j == 38:
                print("*", end="")
            elif 39 <= j <= 40:
                print("#", end="")
            elif 41 <= j <= 56:
                print("@", end="")
            elif j == 57:
                print("#", end="")
            elif 58 <= j <= 60:
                print("@", end="")
            elif 61 <= j <= 62:
                print("#", end="")
            elif j == 63:
                print("*", end="")
            elif j == 64:
                print(":", end="")
            else:
                print(".", end="")

        elif(i==4):
            if 0 <= j <= 33:
               print(".", end="")
            elif j == 34:
                print(":", end="")
            elif j == 35:
                print("*", end="")
            elif 36 <= j <= 37:
                print("#", end="")
            elif 38 <= j <= 51:
                print("@", end="")
            elif 52 <= j <= 55:
                print("#", end="")
            elif 56 <= j <= 58:
                print("@", end="")
            elif 59 <= j <= 63:
                print("#", end="")
            elif 64 <= j <= 65:
                print("@", end="")
            elif j == 66:
                print("*", end="")
            elif j == 67:
                print(":", end="")
            else:
                print(".", end="")

        elif(i==5):
            if 0 <= j <= 31:
                print(".", end="")
            elif j == 32:
                print(":", end="")
            elif j == 33:
                print("#", end="")
            elif 34 <= j <= 35:
                print("@", end="")
            elif j == 36:
                print("#", end="")
            elif 37 <= j <= 50:
                print("@", end="")
            elif 51 <= j <= 52:
                print("#", end="")
            elif 53 <= j <= 59:
                print("@", end="")
            elif j == 60:
                print("#", end="")
            elif 61 <= j <= 63:
                print("@", end="")
            elif 64 <= j <= 68:
                print("#", end="")
            elif j == 69:
                print(":", end="")
            else:
                print(".", end="")


        elif(i==6):
            if 0 <= j <= 29:
                print(".", end="")
            elif j == 30:
                print(":", end="")
            elif j == 31:
                print("#", end="")
            elif 32 <= j <= 39:
                print("@", end="")
            elif j == 40:
                print("#", end="")
            elif 41 <= j <= 42:
                print("@", end="")
            elif 43 <= j <= 53:
                print("#", end="")
            elif 54 <= j <= 56:
                print("@", end="")
            elif j == 57:
                print("#", end="")
            elif 58 <= j <= 59:
                print("@", end="")
            elif 60 <= j <= 61:
                print("#", end="")
            elif 62 <= j <= 65:
                print("@", end="")
            elif 66 <= j <= 67:
                print("#", end="")
            elif 68 <= j <= 69:
                print("@", end="")
            elif j == 70:
                print("*", end="")
            else:
                print(".", end="")

        elif(i==7):
            if 0 <= j <= 28:
                print(".", end="")
            elif j == 29:
                print(":", end="")
            elif 30 <= j <= 33:
                print("@", end="")
            elif j == 34:
                print("#", end="")
            elif 35 <= j <= 38:
                print("*", end="")
            elif 39 <= j <= 46:
                print(":", end="")
            elif 47 <= j <= 48:
                print(".", end="")
            elif 49<=j<=50:
                print(":", end="")
            elif j == 51:
                print(".", end="")
            elif 52 <= j <= 55:
                print(":", end="")
            elif 56 <= j <= 60:
                print("*", end="")
            elif 61 <= j <= 62:
                print("#", end="")
            elif 63 <= j <= 65:
                print("@", end="")
            elif 66 <= j <= 67:
                print("#", end="")
            elif j == 68:
                print("@", end="")
            elif 69 <= j <= 70:
                print("#", end="")
            elif j == 71:
                print("*", end="")
            else:
                print(".", end="")

        elif(i==8):
            if 0 <= j <= 27:
                print(".", end="")
            elif j == 28:
                print(":", end="")
            elif 29 <= j <= 31:
                print("@", end="")
            elif 32 <= j <= 33:
                print("*", end="")
            elif 34 <= j <= 39:
                print(":", end="")
            elif 40 <= j <= 57:
                print(".", end="")
            elif 58 <= j <= 62:
                print(":", end="")
            elif j <=63 and j>=64:
                print("*", end="")
            elif j == 65:
                print("#", end="")
            elif 66 <= j <= 67:
                print("@", end="")
            elif 68 <= j <= 70:
                print("#", end="")
            elif j == 71:
                print("@", end="")
            elif j == 72:
                print("#", end="")
            else:
                print(".", end="")


        elif(i==9):
            if 0 <= j <= 26:
                print(".", end="")
            elif j == 27:
                print(":", end="")
            elif 28 <= j <= 30:
                print("@", end="")
            elif 31 <= j <= 33:
                print("*", end="")
            elif 34 <= j <= 41:
                print(":", end="")
            elif 42 <= j <= 58:
                print(".", end="")
            elif 59 <= j <= 65:
                print(":", end="")
            elif j == 66:
                print("*", end="")
            elif j == 67:
                print("#", end="")
            elif 68 <= j <= 70:
                print("@", end="")
            elif 71 <= j <= 72:
                print("#", end="")
            elif j == 73:
                print("*", end="")
            else:
                print(".", end="")

        elif(i==10):
            if 0 <= j <= 26:
                print(".", end="")
            elif 27 <= j <= 29:
                print("@", end="")
            elif 30 <= j <= 33:
                print("*", end="")
            elif 34 <= j <= 40:
                print(":", end="")
            elif 41 <= j <= 58:
                print(".", end="")
            elif 59 <= j <= 66:
                print(":", end="")
            elif 67 <= j <= 68:
                print("*", end="")
            elif j == 69:
                print("#", end="")
            elif 70 <= j <= 71:
                print("@", end="")
            elif 72 <= j <= 73:
                print("#", end="")
            else:
                print(".", end="")

        elif(i==11):
            if 0 <= j <= 26:
                 print(".", end="")
            elif 27 <= j <= 28:
                print("@", end="")
            elif 29 <= j <= 30:
                print("*", end="")
            elif j == 31:
                print("#", end="")
            elif 32 <= j <= 33:
                print("*", end="")
            elif 34 <= j <= 40:
                print(":", end="")
            elif 41 <= j <= 60:
                print(".", end="")
            elif 61 <= j <= 66:
                print(":", end="")
            elif 67 <= j <= 68:
                print("*", end="")
            elif j == 69:
                print("#", end="")
            elif 70 <= j <= 72:
                print("@", end="")
            elif j == 73:
                print("#", end="")
            elif j == 74:
                print("*", end="")
            else:
                print(".", end="")


        elif(i==12):
            if 0 <= j <= 26:
                print(".", end="")
            elif 27 <= j <= 28:
                print("@", end="")
            elif 29 <= j <= 30:
                print("*", end="")
            elif j == 31:
                print("#", end="")
            elif 32 <= j <= 33:
                print("*", end="")
            elif 34 <= j <= 38:
                print(":", end="")
            elif 39 <= j <= 60:
                print(".", end="")
            elif 61 <= j <= 66:
                print(":", end="")
            elif 67 <= j <= 68:
                print("*", end="")
            elif 69 <= j <= 70:
                print("#", end="")
            elif 71 <= j <= 72:
                print("@", end="")
            elif j == 73:
                print("#", end="")
            elif j == 74:
                print("*", end="")
            else:
                print(".", end="")

        elif(i==13):
            if 0 <= j <= 26:
                print(".", end="")
            elif j == 27:
                print("#", end="")
            elif j == 28:
                print("@", end="")
            elif j == 29:
                print("#", end="")
            elif j == 30:
                print("*", end="")
            elif j == 31:
                print("#", end="")
            elif 32 <= j <= 33:
                print("*", end="")
            elif 34 <= j <= 40:
                print(":", end="")
            elif 41 <= j <= 60:
                print(".", end="")
            elif 61 <= j <= 65:
                print(":", end="")
            elif 66 <= j <= 68:
                print("*", end="")
            elif j == 69:
                print("#", end="")
            elif 70 <= j <= 72:
                print("@", end="")
            elif 73 <= j <= 74:
                print("#", end="")
            else:
                print(".", end="")


        elif(i==14):
            if 0 <= j <= 26:
                print(".", end="")
            elif j == 27:
                print("*", end="")
            elif j == 28:
                print("@", end="")
            elif j == 29:
                print("#", end="")
            elif j == 30:
                print("*", end="")
            elif j == 31:
                print("#", end="")
            elif 32 <= j <= 33:
                print("*", end="")
            elif 34 <= j <= 37:
                print(":", end="")
            elif 38 <= j <= 59:
                print(".", end="")
            elif 60 <= j <= 65:
                print(":", end="")
            elif 66 <= j <= 68:
                print("*", end="")
            elif j == 69:
                print("#", end="")
            elif 70 <= j <= 73:
                print("@", end="")
            elif j == 74:
                print("#", end="")
            else:
                print(".", end="")


        elif(i==15):
            if 0 <= j <= 26:
                 print(".", end="")
            elif j == 27:
                print(":", end="")
            elif j == 28:
                print("@", end="")
            elif j == 29:
                print("#", end="")
            elif j == 30:
                print("*", end="")
            elif j == 31:
                print("#", end="")
            elif 32 <= j <= 33:
                print("*", end="")
            elif 34 <= j <= 36:
                print(":", end="")
            elif 37 <= j <= 58:
                print(".", end="")
            elif 59 <= j <= 64:
                print(":", end="")
            elif 65 <= j <= 67:
                print("*", end="")
            elif 68 <= j <= 69:
                print("#", end="")
            elif 70 <= j <= 73:
                print("@", end="")
            elif j == 74:
                print("#", end="")
            else:
                print(".", end="")

        elif(i==16):
            if 0 <= j <= 26:
                print(".", end="")
            elif j == 27:
                print(":", end="")
            elif j == 28:
                print("@", end="")
            elif j == 29:
                print("#", end="")
            elif 30 <= j <= 33:
                print("*", end="")
            elif 34 <= j <= 41:
                print(":", end="")
            elif 42 <= j <= 50:
                print(".", end="")
            elif 51 <= j <= 63:
                print(":", end="")
            elif 64 <= j <= 67:
                print("*", end="")
            elif j == 68:
                print("#", end="")
            elif 69 <= j <= 73:
                print("@", end="")
            elif j == 74:
                print("*", end="")
            else:
                print(".", end="")

        elif(i==17):
            if 0 <= j <= 25:
                print(".", end="")
            elif j == 26:
                print("*", end="")
            elif j == 27:
                print("#", end="")
            elif 28 <= j <= 29:
                print("@", end="")
            elif 30 <= j <= 33:
                print("*", end="")
            elif 34 <= j <= 41:
                print(":", end="")
            elif j == 42:
                print("*", end="")
            elif 43 <= j <= 44:
                print(":", end="")
            elif 45 <= j <= 48:
                print(".", end="")
            elif 49 <= j <= 53:
                print(":", end="")
            elif j == 54:
                print("*", end="")
            elif 55 <= j <= 63:
                print(":", end="")
            elif 64 <= j <= 67:
                print("*", end="")
            elif j == 68:
                print("#", end="")
            elif 69 <= j <= 72:
                print("@", end="")
            elif 73 <= j <= 75:
                print("*", end="")
            elif j == 76:
                print(":", end="")
            else:
                print(".", end="")


        elif(i==18):
            if 0 <= j <= 25:
                print(".", end="")
            elif j == 26:
                print("*", end="")
            elif 27 <= j <= 28:
                print("#", end="")
            elif j == 29:
                print("@", end="")
            elif 30 <= j <= 33:
                print("*", end="")
            elif j == 34:
                print("#", end="")
            elif j == 35:
                print("*", end="")
            elif 36 <= j <= 39:
                print("#", end="")
            elif 40 <= j <= 41:
                print("*", end="")
            elif j == 42:
                print(":", end="")
            elif j == 43:
                print("*", end="")
            elif j == 44:
                print(":", end="")
            elif 45 <= j <= 49:
                print(".", end="")
            elif 50 <= j <= 51:
                print(":", end="")
            elif 52 <= j <= 53:
                print("*", end="")
            elif j == 54:
                print(":", end="")
            elif 55 <= j <= 58:
                print("#", end="")
            elif 59 <= j <= 61:
                print("*", end="")
            elif 62 <= j <= 64:
                print(":", end="")
            elif 65 <= j <= 68:
                print("*", end="")
            elif 69 <= j <= 70:
                print("@", end="")
            elif j == 71:
                print("#", end="")
            elif 72 <= j <= 75:
                print("*", end="")
            elif j == 76:
                print(":", end="")
            else:
                print(".", end="")

        elif i==19:
            if 0 <= j <= 25:
                print(".", end="")
            elif j == 26:
                print(":", end="")
            elif 27 <= j <= 29:
                print("#", end="")
            elif 30 <= j <= 32:
                print("*", end="")
            elif 33 <= j <= 34:
                print("#", end="")
            elif 35 <= j <= 39:
                print("*", end="")
            elif 40 <= j <= 44:
                print(":", end="")
            elif 45 <= j <= 51:
                print(".", end="")
            elif 52 <= j <= 53:
                print(":", end="")
            elif j == 54:
                print(".", end="")
            elif j == 55:
                print(":", end="")
            elif 56 <= j <= 58:
                print("*", end="")
            elif j == 59:
                print(":", end="")
            elif 60 <= j <= 61:
                print("*", end="")
            elif j == 62:
                print(":", end="")
            elif 63 <= j <= 66:
                print(":", end="")
            elif 67 <= j <= 69:
                print("*", end="")
            elif j == 70:
                print("@", end="")
            elif j == 71:
                print("#", end="")
            elif 72 <= j <= 73:
                print("*", end="")
            elif j == 74:
                print(":", end="")
            elif j==75:
                print("*", end="")
            elif 76<=j<=78:
                print(":",end="")
            else:
                print(".", end="")


        elif i==20:
            if 0 <= j <= 26:
                print(".", end="")
            elif j == 27:
                print(":", end="")
            elif 28 <= j <= 29:
                print("#", end="")
            elif 30 <= j <= 34:
                print("*", end="")
            elif 35 <= j <= 42:
                print(":", end="")
            elif 43 <= j <= 44:
                print("*", end="")
            elif 45 <= j <= 49:
                print(":", end="")
            elif 50 <= j <= 58:
                print(".", end="")
            elif 59 <= j <= 61:
                print(":", end="")
            elif 62 <= j <= 63:
                print(".", end="")
            elif 64 <= j <= 65:
                print(":", end="")
            elif 66 <= j <= 68:
                print("*", end="")
            elif 69 <= j <= 70:
                print("#", end="")
            elif j == 71:
                print("*", end="")
            elif 72 <= j <= 76:
                print(":", end="")
            else:
                print(".", end="")

        elif i==21:
            if 0 <= j <= 27:
                print(".", end="")
            elif 28 <= j <= 31:
                print("*", end="")
            elif 32 <= j <= 41:
                print(":", end="")
            elif 42 <= j <= 43:
                print("*", end="")
            elif 44 <= j <= 50:
                print(":", end="")
            elif 51 <= j <= 61:
                print(".", end="")
            elif 62 <= j <= 65:
                print(":", end="")
            elif 66 <= j <= 68:
                print("*", end="")
            elif j == 69:
                print("#", end="")
            elif j == 70:
                print("*", end="")
            elif j == 71:
                print(":", end="")
            elif j == 72:
                print(".", end="")
            elif 73 <= j <= 75:
                print(":", end="")
            else:
                print(".", end="")

        elif i==22:
            if 0 <= j <= 27:
                print(".", end="")
            elif j == 28:
                print("*", end="")
            elif j == 29:
                print("#", end="")
            elif 30 <= j <= 31:
                print("*", end="")
            elif 32 <= j <= 40:
                print(":", end="")
            elif 41 <= j <= 43:
                print("*", end="")
            elif j == 44:
                print(":", end="")
            elif j == 45:
                print(".", end="")
            elif 46 <= j <= 51:
                print(":", end="")
            elif 52 <= j <= 61:
                print(".", end="")
            elif 62 <= j <= 64:
                print(":", end="")
            elif 65 <= j <= 69:
                print("*", end="")
            elif j == 70:
                print(":", end="")
            elif 71 <= j <= 73:
                print(".", end="")
            elif 74 <= j <= 75:
                print(":", end="")
            else:
                print(".", end="")

        elif i==23:
            if 0 <= j <= 27:
                print(".", end="")
            elif j == 28:
                print(":", end="")
            elif j == 29:
                print("#", end="")
            elif 30 <= j <= 32:
                print("*", end="")
            elif 33 <= j <= 40:
                print(":", end="")
            elif 41 <= j <= 43:
                print("*", end="")
            elif j == 44:
                print(":", end="")
            elif j == 45:
                print(".", end="")
            elif 46 <= j <= 50:
                print(":", end="")
            elif 51 <= j <= 61:
                print(".", end="")
            elif 62 <= j <= 64:
                print(":", end="")
            elif 65 <= j <= 69:
                print("*", end="")
            elif 70 <= j <= 74:
                print(":", end="")
            else:
                print(".", end="")

        elif i==24:
            if 0 <= j <= 28:
                print(".", end="")
            elif j == 29:
                print("*", end="")
            elif j == 30:
                print("#", end="")
            elif 31 <= j <= 32:
                print("*", end="")
            elif 33 <= j <= 36:
                print(":", end="")
            elif 37 <= j <= 40:
                print(".", end="")
            elif j == 41:
                print(":", end="")
            elif j == 42:
                print("*", end="")
            elif 43 <= j <= 44:
                print(":", end="")
            elif 45 <= j <= 46:
                print(".", end="")
            elif 47 <= j <= 51:
                print(":", end="")
            elif 52 <= j <= 60:
                print(".", end="")
            elif 61 <= j <= 64:
                print(":", end="")
            elif 65 <= j <= 69:
                print("*", end="")
            elif 70 <= j <= 73:
                print(":", end="")
            else:
                print(".", end="")

        elif i==25:
            if 0 <= j <= 29:
                print(".", end="")
            elif 30 <= j <= 32:
                print("*", end="")
            elif 33 <= j <= 36:
                print(":", end="")
            elif 37 <= j <= 39:
                print(".", end="")
            elif j == 40:
                print(":", end="")
            elif 41 <= j <= 42:
                print("*", end="")
            elif j == 43:
                print(":", end="")
            elif 44 <= j <= 46:
                print(".", end="")
            elif 47 <= j <= 51:
                print(":", end="")
            elif 52 <= j <= 60:
                print(".", end="")
            elif 61 <= j <= 63:
                print(":", end="")
            elif 64 <= j <= 68:
                print("*", end="")
            elif 69 <= j <= 72:
                print(":", end="")
            else:
                print(".", end="")

        elif i==26:
            if 0 <= j <= 29:
                print(".", end="")
            elif j == 30:
                print(":", end="")
            elif j == 31:
                print("#", end="")
            elif j == 32:
                print("*", end="")
            elif 33 <= j <= 36:
                print(":", end="")
            elif 37 <= j <= 39:
                print(".", end="")
            elif j == 40:
                print(":", end="")
            elif 41 <= j <= 42:
                print("#", end="")
            elif 43 <= j <= 44:
                print("*", end="")
            elif 45 <= j <= 46:
                print(":", end="")
            elif 47 <= j <= 50:
                print("*", end="")
            elif j == 51:
                print(":", end="")
            elif 52 <= j <= 59:
                print(".", end="")
            elif 60 <= j <= 63:
                print(":", end="")
            elif 64 <= j <= 69:
                print("*", end="")
            else:
                print(".", end="")

        elif i==27:
            if 0 <= j <= 30:
                print(".", end="")
            elif j == 31:
                print("#", end="")
            elif 32 <= j <= 33:
                print("*", end="")
            elif 34 <= j <= 40:
                print(":", end="")
            elif 41 <= j <= 46:
                print("*", end="")
            elif 47 <= j <= 51:
                print(":", end="")
            elif 52 <= j <= 59:
                print(".", end="")
            elif 60 <= j <= 63:
                print(":", end="")
            elif 64 <= j <= 68:
                print("*", end="")
            elif j == 69:
                print(":", end="")
            else:
                print(".", end="")

        elif i==28:
            if 0 <= j <= 30:
                print(".", end="")
            elif 31 <= j <= 33:
                print("*", end="")
            elif 34 <= j <= 38:
                print(":", end="")
            elif 39 <= j <= 41:
                print("*", end="")
            elif 42 <= j <= 45:
                print(":", end="")
            elif 46 <= j <= 48:
                print(".", end="")
            elif 49 <= j <= 56:
                print(":", end="")
            elif 57 <= j <= 59:
                print(".", end="")
            elif 60 <= j <= 64:
                print(":", end="")
            elif 65 <= j <= 68:
                print("*", end="")
            elif j == 69:
                print(":", end="")
            else:
                print(".", end="")
        elif i==29:
            if 0 <= j <= 30:
                print(".", end="")
            elif j == 31:
                print(":", end="")
            elif j == 32:
                print("#", end="")
            elif j == 33:
                print("*", end="")
            elif 34 <= j <= 35:
                print(":", end="")
            elif 36 <= j <= 37:
                print(".", end="")
            elif 38 <= j <= 39:
                print(":", end="")
            elif 40 <= j <= 43:
                print("#", end="")
            elif 44 <= j <= 53:
                print("*", end="")
            elif j == 54:
                print(":", end="")
            elif 55 <= j <= 59:
                print(".", end="")
            elif 60 <= j <= 63:
                print(":", end="")
            elif 64 <= j <= 68:
                print("*", end="")
            elif j == 69:
                print(":", end="")
            else:
                print(".", end="")

        elif i==30:
            if 0 <= j <= 31:
                print(".", end="")
            elif 32 <= j <= 34:
                print("*", end="")
            elif j == 35:
                print(":", end="")
            elif 36 <= j <= 37:
                print(".", end="")
            elif 38 <= j <= 40:
                print(":", end="")
            elif 41 <= j <= 43:
                print("*", end="")
            elif 44 <= j <= 51:
                print(":", end="")
            elif 52 <= j <= 59:
                print(".", end="")
            elif 60 <= j <= 63:
                print(":", end="")
            elif 64 <= j <= 68:
                print("*", end="")
            elif j == 69:
                print(":", end="")
            else:
                print(".", end="")

        elif i==31:
            if 0 <= j <= 31:
                print(".", end="")
            elif j == 32:
                print(":", end="")
            elif j == 33:
                print("*", end="")
            elif 34 <= j <= 45:
                print(":", end="")
            elif 46 <= j <= 57:
                print(".", end="")
            elif 58 <= j <= 61:
                print(":", end="")
            elif 62 <= j <= 67:
                print("*", end="")
            elif j == 68:
                print(":", end="")
            else:
                print(".", end="")

        elif i==32:
            if 0 <= j <= 32:
                 print(".", end="")
            elif j == 33:
                print(":", end="")
            elif j == 34:
                print("*", end="")
            elif 35 <= j <= 47:
                print(":", end="")
            elif 48 <= j <= 56:
                print(".", end="")
            elif 57 <= j <= 59:
                print(":", end="")
            elif 60 <= j <= 62:
                print("*", end="")
            elif 63 <= j <= 64:
                print(":", end="")
            elif 65 <= j <= 67:
                print("*", end="")
            elif j == 68:
                print(":", end="")
            else:
                print(".", end="")

        elif i==33:
            if 0 <= j <= 34:
                print(".", end="")
            elif 35 <= j <= 37:
                print("*", end="")
            elif 38 <= j <= 41:
                print(":", end="")
            elif j == 42:
                print(".", end="")
            elif j == 43:
                print(":", end="")
            elif 44 <= j <= 55:
                print(".", end="")
            elif 56 <= j <= 58:
                print(":", end="")
            elif 59 <= j <= 62:
                print("*", end="")
            elif 63 <= j <= 66:
                print(":", end="")
            elif j == 67:
                print("*", end="")
            elif j == 68:
                print(":", end="")
            else:
                print(".", end="")

        elif i==34:
            if 0 <= j <= 35:
                print(".", end="")
            elif j == 36:
                print("*", end="")
            elif j == 37:
                print("#", end="")
            elif j == 38:
                print("*", end="")
            elif 39 <= j <= 41:
                print(":", end="")
            elif 42 <= j <= 54:
                print(".", end="")
            elif 55 <= j <= 56:
                print(":", end="")
            elif 57 <= j <= 60:
                print("*", end="")
            elif 61 <= j <= 67:
                print(":", end="")
            elif 68 <= j <= 69:
                print("*", end="")
            elif j == 70:
                print(":", end="")
            else:
                print(".", end="")

        elif i==35:
            if 0 <= j <= 35:
                print(".", end="")
            elif j == 36:
                print(":", end="")
            elif j == 37:
                print("@", end="")
            elif 38 <= j <= 39:
                print("#", end="")
            elif j == 40:
                print("*", end="")
            elif 41 <= j <= 42:
                print(":", end="")
            elif 43 <= j <= 51:
                print(".", end="")
            elif 52 <= j <= 54:
                print(":", end="")
            elif j == 55:
                print("*", end="")
            elif 56 <= j <= 57:
                print("#", end="")
            elif j == 58:
                print("*", end="")
            elif 59 <= j <= 67:
                print(":", end="")
            elif 68 <= j <= 70:
                print("*", end="")
            elif 71 <= j <= 73:
                print(":", end="")
            else:
                print(".", end="")
        elif i==36:
            if 0 <= j <= 36:
                print(".", end="")
            elif j == 37:
                print("#", end="")
            elif j == 38:
                print("@", end="")
            elif 39 <= j <= 41:
                print("#", end="")
            elif 42 <= j <= 43:
                print("*", end="")
            elif 44 <= j <= 49:
                print(":", end="")
            elif 50 <= j <= 52:
                print("*", end="")
            elif 53 <= j <= 54:
                print("#", end="")
            elif 55 <= j <= 56:
                print("*", end="")
            elif 57 <= j <= 68:
                print(":", end="")
            elif 69 <= j <= 74:
                print("*", end="")
            elif 75 <= j <= 76:
                print("#", end="")
            elif j == 77:
                print("*", end="")
            elif j == 78:
                print(":", end="")
            else:
                print(".", end="")

        elif i==37:
            if 0 <= j <= 36:
                print(".", end="")
            elif j == 37:
                print(":", end="")
            elif 38 <= j <= 44:
                print("#", end="")
            elif 45 <= j <= 48:
                print("*", end="")
            elif 49 <= j <= 50:
                print("#", end="")
            elif 51 <= j <= 53:
                print("*", end="")
            elif 54 <= j <= 61:
                print(":", end="")
            elif 62 <= j <= 63:
                print(".", end="")
            elif 64 <= j <= 69:
                print(":", end="")
            elif j == 70:
                print("*", end="")
            elif 71 <= j <= 75:
                print(":", end="")
            elif j == 76:
                print("*", end="")
            elif 77 <= j <= 80:
                print("#", end="")
            elif j == 81:
                print("*", end="")
            elif j == 82:
                print(":", end="")
            else:
                print(".", end="")

        elif i==38:
            if 0 <= j <= 37:
                print(".", end="")
            elif 38 <= j <= 42:
                print("#", end="")
            elif 43 <= j <= 44:
                print("*", end="")
            elif 45 <= j <= 57:
                print(":", end="")
            elif 58 <= j <= 65:
                print(".", end="")
            elif 66 <= j <= 68:
                print(":", end="")
            elif j == 69:
                print("*", end="")
            elif 70 <= j <= 77:
                print(":", end="")
            elif j == 78:
                print("*", end="")
            elif 79 <= j <= 82:
                print("@", end="")
            elif j == 83:
                print("#", end="")
            elif j == 84:
                print("*", end="")
            else:
                print(".", end="")

        elif i==39:
            if 0 <= j <= 34:
                print(".", end="")
            elif j == 35:
                print(":", end="")
            elif 36 <= j <= 43:
                print("#", end="")
            elif j == 44:
                print("*", end="")
            elif 45 <= j <= 53:
                print(":", end="")
            elif 54 <= j <= 65:
                print(".", end="")
            elif 66 <= j <= 68:
                print(":", end="")
            elif j == 69:
                print("*", end="")
            elif 70 <= j <= 74:
                print(".", end="")
            elif j == 75:
                print(":", end="")
            elif j == 76:
                print("#", end="")
            elif j == 77:
                print("@", end="")
            elif j == 78:
                print("#", end="")
            elif 79 <= j <= 85:
                print("@", end="")
            elif j == 86:
                print("#", end="")
            elif j == 87:
                print("*", end="")
            elif 88 <= j <= 89:
                print(":", end="")
            else:
                print(".", end="")


        elif i==40:
            if 0 <= j <= 29:
                print(".", end="")
            elif j == 30:
                print(":", end="")
            elif j == 31:
                print("*", end="")
            elif 32 <= j <= 33:
                print("#", end="")
            elif 34 <= j <= 38:
                print("@", end="")
            elif j == 39:
                print("#", end="")
            elif 40 <= j <= 41:
                print("*", end="")
            elif 42 <= j <= 44:
                print("#", end="")
            elif j == 45:
                print("*", end="")
            elif j == 46:
                print(":", end="")
            elif j == 47:
                print(".", end="")
            elif 48 <= j <= 50:
                print(":", end="")
            elif 51 <= j <= 64:
                print(".", end="")
            elif 65 <= j <= 70:
                print(":", end="")
            elif 71 <= j <= 73:
                print(".", end="")
            elif j == 74:
                print(":", end="")
            elif j == 75:
                print("#", end="")
            elif 76 <= j <= 77:
                print("@", end="")
            elif 78 <= j <= 80:
                print("#", end="")
            elif 81 <= j <= 90:
                print("@", end="")
            elif 91 <= j <= 92:
                print("#", end="")
            elif j == 93:
                print("*", end="")
            elif 94 <= j <= 95:
                print(":", end="")
            else:
                print(".", end="")
        elif i==41:
            if 0 <= j <= 26:
                print(".", end="")
            elif j == 27:
                print(":", end="")
            elif j == 28:
                print("*", end="")
            elif j == 29:
                print("#", end="")
            elif 30 <= j <= 39:
                print("@", end="")
            elif j == 40:
                print("#", end="")
            elif 41 <= j <= 46:
                print("*", end="")
            elif 47 <= j <= 48:
                print(":", end="")
            elif 49 <= j <= 64:
                print(".", end="")
            elif 65 <= j <= 69:
                print(":", end="")
            elif 70 <= j <= 71:
                print(".", end="")
            elif j == 72:
                print("*", end="")
            elif 73 <= j <= 78:
                print("#", end="")
            elif j == 79:
                print("@", end="")
            elif 80 <= j <= 83:
                print("#", end="")
            elif j == 84:
                print("@", end="")
            elif 85 <= j <= 89:
                print("#", end="")
            elif 90 <= j <= 94:
                print("@", end="")
            elif 95 <= j <= 97:
                print("#", end="")
            elif j == 98:
                print("*", end="")
            else:
                print(":", end="")

        elif i==42:
            if 0 <= j <= 22:
                print(".", end="")
            elif j == 23:
                print(":", end="")
            elif j == 24:
                print("*", end="")
            elif 25 <= j <= 26:
                print("#", end="")
            elif 27 <= j <= 39:
                print("@", end="")
            elif 40 <= j <= 41:
                print("#", end="")
            elif 42 <= j <= 46:
                print("*", end="")
            elif 47 <= j <= 48:
                print(":", end="")
            elif 49 <= j <= 63:
                print(".", end="")
            elif 64 <= j <= 68:
                print(":", end="")
            elif j == 69:
                print("*", end="")
            elif j == 70:
                print("#", end="")
            elif 71 <= j <= 72:
                print("@", end="")
            elif 73 <= j <= 77:
                print("#", end="")
            elif j == 78:
                print("@", end="")
            elif 79 <= j <= 91:
                print("#", end="")
            else:
                print("@", end="")

        elif i==43:
            if 0 <= j <= 18:
                print(".", end="")
            elif j == 19:
                print(":", end="")
            elif j == 20:
                print("*", end="")
            elif 21 <= j <= 22:
                print("#", end="")
            elif 23 <= j <= 40:
                print("@", end="")
            elif 41 <= j <= 42:
                print("#", end="")
            elif 43 <= j <= 44:
                print("*", end="")
            elif 45 <= j <= 48:
                print(":", end="")
            elif 49 <= j <= 62:
                print(".", end="")
            elif 63 <= j <= 66:
                print(":", end="")
            elif j == 67:
                print("*", end="")
            elif j == 68:
                print("#", end="")
            elif j == 69:
                print("@", end="")
            elif 70 <= j <= 77:
                print("#", end="")
            elif 78 <= j <= 79:
                print("@", end="")
            elif 80 <= j <= 93:
                print("#", end="")
            else:
                print("@", end="")

        elif i==44:
            if 0 <= j <= 16:
                print(".", end="")
            elif j == 17:
                print("*", end="")
            elif j == 18:
                print("#", end="")
            elif 19 <= j <= 25:
                print("@", end="")
            elif 26 <= j <= 27:
                print("#", end="")
            elif j == 28:
                print("@", end="")
            elif 29 <= j <= 33:
                print("#", end="")
            elif 34 <= j <= 41:
                print("@", end="")
            elif j == 42:
                print("#", end="")
            elif 43 <= j <= 45:
                print("*", end="")
            elif 46 <= j <= 48:
                print(":", end="")
            elif 49 <= j <= 61:
                print(".", end="")
            elif 62 <= j <= 63:
                print(":", end="")
            elif j == 64:
                print("*", end="")
            elif j == 65:
                print("#", end="")
            elif 66 <= j <= 67:
                print("@", end="")
            elif 68 <= j <= 98:
                print("#", end="")
            else:
                print("@", end="")

        elif i==45:
            if 0 <= j <= 14:
                print(".", end="")
            elif j == 15:
                print("*", end="")
            elif 16 <= j <= 22:
                print("@", end="")
            elif 23 <= j <= 35:
                print("#", end="")
            elif 36 <= j <= 42:
                print("@", end="")
            elif j == 43:
                print("#", end="")
            elif 44 <= j <= 46:
                print("*", end="")
            elif 47 <= j <= 49:
                print(":", end="")
            elif 50 <= j <= 58:
                print(".", end="")
            elif 59 <= j <= 60:
                print(":", end="")
            elif j == 61:
                print("*", end="")
            else:
                print("#", end="")

        elif i==46:
            if 0 <= j <= 12:
                print(".", end="")
            elif j == 13:
                print(":", end="")
            elif j == 14:
                print("#", end="")
            elif 15 <= j <= 21:
                print("@", end="")
            elif 22 <= j <= 24:
                print("#", end="")
            elif j == 25:
                print("@", end="")
            elif 26 <= j <= 37:
                print("#", end="")
            elif 38 <= j <= 43:
                print("@", end="")
            elif j == 44:
                print("#", end="")
            elif 45 <= j <= 46:
                print("*", end="")
            elif 47 <= j <= 54:
                print(":", end="")
            elif j == 55:
                print(":", end="")
            elif j == 56:
                print("*", end="")
            else:
                print("#", end="")

        elif i==47:
            if 0 <= j <= 11:
                print(".", end="")
            elif j == 12:
                print("*", end="")
            elif 13 <= j <= 19:
                print("@", end="")
            elif 20 <= j <= 38:
                print("#", end="")
            elif j == 39:
                print("@", end="")
            elif 40 <= j <= 42:
                print("#", end="")
            elif j == 43:
                print("@", end="")
            elif j == 44:
                print("#", end="")
            elif 45 <= j <= 46:
                print("@", end="")
            elif 47 <= j <= 54:
                print("#", end="")
            elif 55 <= j <= 56:
                print("@", end="")
            else:
                print("#", end="")

        elif i==48:
            if 0 <= j <= 10:
                print(".", end="")
            elif j == 11:
                print("#", end="")
            elif 12 <= j <= 16:
                print("@", end="")
            elif j == 17:
                print("#", end="")
            elif j == 18:
                print("@", end="")
            elif 19 <= j <= 20:
                print("#", end="")
            elif j == 21:
                print("@", end="")
            elif 22 <= j <= 40:
                print("#", end="")
            elif 41 <= j <= 44:
                print("@", end="")
            elif j == 45:
                print("#", end="")
            elif 46 <= j <= 47:
                print("@", end="")
            elif 48 <= j <= 50:
                print("#", end="")
            elif j == 51:
                print("@", end="")
            elif 52 <= j <= 87:
                print("#", end="")
            elif j == 88:
                print("*", end="")
            else:
                print("#", end="")

        elif i==49:
            if 0 <= j <= 9:
                print(".", end="")
            elif j == 10:
                print("*", end="")
            elif 11 <= j <= 15:
                print("@", end="")
            elif 16 <= j <= 21:
                print("#", end="")
            elif 22 <= j <= 23:
                print("@", end="")
            elif 24 <= j <= 43:
                print("#", end="")
            elif 44 <= j <= 45:
                print("@", end="")
            elif j == 46:
                print("#", end="")
            elif 47 <= j <= 51:
                print("@", end="")
            elif j == 52:
                print("#", end="")
            elif j == 53:
                print("@", end="")
            elif 54 <= j <= 84:
                print("#", end="")
            elif j == 85:
                print("*", end="")
            elif j==86:
                print("*",end="")
            else:
                print("#", end="")
            
    print()




