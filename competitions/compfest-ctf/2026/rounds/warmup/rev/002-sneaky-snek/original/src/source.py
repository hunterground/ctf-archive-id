from hashlib import sha256
import tkinter as tk

def check():
    flag = password_entry.get().strip()

    hsh = sha256(flag.encode()).hexdigest()
    res = f'COMPFEST18{{{flag}_{hsh[:16]}}}'
    result_label.config(text=f"yesss!!! heres your flag: {res}", fg="lime")

    var2 = {}
    charset = '2sYvjWMlXF73bRUOHeTVnZ8gquP9Dtd0cxEp5raJKoI4SyNA6hfwmiGLBzkQ1C'
    fucky = [
        '4LAKsvB\x02\x10tPGYCQVj\x06n2\x1c\x10\x11Zk\x05\x10U\x06dgNilycuH8Mbz7rFRxoOE\x11eD9aqS5h1Ww\x1eJf36X\x16TpI0', 'gljrHw\x035Dc\x16GTzU39F7IniObX\x01oY\x13m\x14x6aRQWqk\x12M0Z\x16yCK81ePVvd\x04tpAJ\x0cSE\x18LsfhuB\x0e\x1b2N', 'phW5MbaOEGI\x0fkdqU\x07nJm\x01\x17jKS3QD\x15gYCVrs96FlAc\x0cvLtu\x002wRPX\x19\x13xe\x19\x157i4ZT\x02B1fo8zN0H', 'fTl350Fk\x02OR\x16wYPmxzpU\x17\x121Z\x0bXd84VHrnI2y\x1b\x0faAG\x06LeWNSj\x0fsCDu9M\x12io\x12hqtKcBv\x1eEQg7J6', 'J\x1bFOaj9\nlnE5v8CN\x18pH\x05KiYe\x03u\tQ10\x0f\x08XycBxUo6V\x0ebMWwA2zIkDPRtg\x03rL\x07qm\x1dSf4dZGhs7T', 'CqzTVfroOvBAIPbDyhLXG\x1bSluF579QZ3jcHa\x0fUtd\x02\x0f\x12e0\x17\r1Y\x11\x1b\x0ewMs8N6m\x00xRW4EpkKJ\x05ing2', '\x15yLExaV3715Ro8\x1a\x1bgwhCU2WS\x0bJOQk\x02\x11KtcH4PDqNj\x0e\x04e9i\x1asflv\x1bZzmFdTb\rAYMX\x036IpGB0rn', '76wDb\x18\x1dlPo\x0cfCg\x0fpdx9WY\x0fQT34t\x13ysric\x108Mm\x0fZuFKIe1\x11vVRnGAXSE2\x1cNqUBHLaJj5\r0\x0bzOkh', '5K\x1dz6XhQ9TF4DMyaA\x10peGk7tUZr\tqnvWm\x15BCY\x15P\x10wliSugxc3\x050b\x04fE\x1eLJ8o\x0f21Vjd\x17HOI\x1bRN', 'p\x04ke\x14a3dtbO0\x1eJgfwQj\x17DP\x05i\x11HV4zvEm\x1bBUS85LZ7nFK1o\x0e\x132WCrT\x0cNl\x10cX6AYMys\x16xqRI9Gu', 'lqt\x02gMG3wrJoP\x02uz\x0e1LNA8Zc7\x19S6h\x18d\x18jvVXa9exnkmE4\x12OiFWTYD5C\x01Bpf2b\x0bKQRHI\t\tsUy\x01', 'yEd\x14RwlAemqst\x10\x07\x14bCSnTzMkrh\x15x\x0c\x1a45LGc9Jj\x07O\x13Qf2v3aigoH7\x12\x00D8Wp1FNBKI6V\x0bU0ZYPX', '\x08P\tyBphn0\x1bDct\nzFfZEQ\x02WK2LdAC\x11rmVvw86\x06e4l\x14XU7k3bGJIoRxTY\x17SO9uMN\x19si5aqj\x15H\x1eg', 'oLCfXYv8Q3Dl\x0fgK1\x13pw\x156jemN\x18\x1bc4i\x0670kS2\x14PUyJ\x12ITBbrtHA\x1aG\x18q\x14sM9ZVRuxFh\x1dnWEOaz5', 'zE7SU\x15a5wgdmIWfsLY9vMZbc\x05tDKln\x1c\x01RG3\x12jhpXAuC2N8Q\x07\x08HJ0FOPyk1\x1164\x00\x1cqV\x15ioxTBr\x00e', 'I\x18CgqzD8vU\x0235\x1dQ6LN\x19\x06p47hRW\x17a\x16bwOX\x06cKAS0JrG\x12BFmfZ2etY\x18\x0f9isj\x03MxlVoHEdTyku1P', '9\x19\x07ZxmK\x14wluI\x0fh4\x13YA8sQGfvoEDeLBn37pdgkP\x17cVTj1\x11\x1eHyJ6W5\x01iaSX\x1bqNOMb2RFr\x13\x0cUztC', '\r1P0\x01cn\x16Ddfyeo2TGK9s3iVwAaZY7\x198EhUM\x1bmCHprOBQFNWx5q4kg\nlv\x1dSLzJ\r\x05bjXu\x176I\x01R\x19', 'U\x16Q\x03bPo7\n\x06pmdY\nzJt8M2fO\x13D3hHsAFwjiL4arx6ZGk\x01yK\rEIu5ln\nc\x12RvVWX0q\x07e9B\x06TgSC1N', 'sm\x19Q\x10\x04AK1OSeCvWDGx\x1dPX\x00pg72n\x1348M\x11Z6N\x1au\x1aB0lfirh\x0ecL\x1eEjkazYIobtH5qRw3U\x1eF9TVJy', '\x10sKvSEeqrtTR6CN8\x08IuiU\x16OA\x16GB\x0ba04xzocb\x1d\rMW2HwP95ml\x11dL\x04V1jykDZYhQn\x07\x1dg7\x13XpJFf', 'Bsi\x0eVRFD1P3T\x0bKtnd\x16yaM\x04Jm\x1bu\x13zbgSw95qCf72W6ojYr\x16hE\x14cAlQ\x08xZ\x11vNUkGO4L\x110IHe\x078X', 'TzsN89vo\x14mK6EZ\x13\x18y\t\x1cCgilDjqaJHw0\n5AL2W3rkc\x14YPfuVhQ71\x14GxX\x10\x10\x0cpUnObFStB4R\x1dMId', 'rV0Gm\x1a\x12H7qJF\nU\x04w\x19f\x0c1D6\x00A\x06iNXsuYlExMdQW9Pz\x0e4OBpo\x1d8bet\x1aaKIZc2gjTSyRLC35vhk\x16', 'qcaSUGKv2Me5\x0fAOfIh6wjWnb\nN\x0eLQ0\x02\x06xEZ\x19P3\x1bH7rCD\roJ14sip\x08zmB9R\x0eku\x07lVFYT\x058gtXy', '\x14OJaz\x0fnrQU\x0c1wfc08uZ\x19\x16LGNh\x0fFRVAysEek\x0fl\n3BqMItKH\x1aYTdi957CgXP6m2xvW\x154oSb\x12p\rjD', 'n\n\x14if3Z7c\x0fkBwg4\x0fldu9\x06W\x08Jq0Kvhoy6TNFxIC8\x02sV\x11MLQ\x1amY\x00\x01OUjrz\x1bDG1beHEXPp5RaS2A', '2t\x0eso\x1dykB\x0bWCvSwPpbr\x04T4YjmV1hMeXd\x0fi6I\x00xKDcf\x18ulAgn8a\x0f\x1dON5R\x13QJE9LqFHUZ\x04\x03Gz73', 'DIuxynU72\x1e6\x02b8s\x1e\x06HKQiB\x0cPZtOcv\x0bC5RXSLA0pNM\x11\x029JgmzwTh4\x063\x19\x08qFY\x1bVa1dlrjGWeEkf', '\x10BVsurx\x12OAtMX6\x19qmKjHpd3b1\x04f\x07i\x01aoCInLZSNQ9Fl2R\x01\x1a4Jvz0h\x18\x068GP5\x0eeUc\rEWyTDwk7Yg', 'a\x08yQsuNhnT\x074WeCMv7\x00K2x\x14pL3GFEloDX\x03\x1d\x03S\x10c\nt9qijfYUI80ArOgR5\x12\x0ezPHV6\x1eBkdwJZ1b', 'OzgC\x15B5\x151n0ojSQe79ZLxv\x14KFYTJ2tpiwGmyW4\x1d\x1c\x14\x18\nk\x00lPqNXEHMs\x0bfhV8R\x1e\x0cb3IcrAUaDd6', '\x1c\x18\x022\x074RjyVF60UuH\x04Sq7wokBZsC81zOYtAfraxM9Pd\x07hpIbvgDW\x1cQ\x1aiNJm\x16G53\x0fLeXlKnE\x11T\n', '\n9\x1dHxQ\x1bqRko\x0elz5gZ4VMuFeYb\x18ywN\x1aJrL\x01cXj8KTd1\nW6IDa\x08spitABEP3\nUv7\x1en0mOCf\x14GS2', 'by3LJ\x10d\x15\x03\x01BKvfnTtceGgxA\x10\x1cO8ms4\x022wFrzSkCXVDNYHap0iQUo91q\x07\t5ZMRluj\x0e\x0fEWh7\x0cP6I', 'S32UTOY\x191AqDMEHy8Vtlvm4\x1bQfhnbrdGe5R\x08\x0eBwg\x04pWNK\x02Z\x0fs\x1az9J7C\nIPkLi\x0eouaxcF6\x02\x0bjX', '\x12AKkmT7pWjyY\x0esUV\x01u1CbL\x1dxh\x06N\x05\x10\x01wDovarP4zS9qf6ZcIF\x085BOdi\ne3\x02gtl8J\x170REHQ2GXM', 'Zl1cLbeKwI68\x08\x020uS\x0eD7zjC\x08MhN\x0cHp9E5Jit\x17qQn\x19fVxYUGs\x13y4gTOFmWP\x06X2a\x16\x01RdvA\x05Bkor3', 'rSOlZs\x1budW2F\x16EL\x0b\x03DAc\x023GihK\x1ezCReaXYnJQ7\nIv4tT\x03VN81PxqyMbmf5wBj\x1a\x006og\x16H0U\x059k', 'MIjSBvw5FKD\x04aP\x02O9\x1drk2\x15fE\x18UX87xQt6eG0nu\x0fq\x01\x07pl\x0fgcz\x07H\x08sVhdTWoJ\x11RibLNAZ3Y4Cm1', 'a\x0englr8XJ\x1eyEsUZfVijkT\x07DGIcvF\x03Yh74ubo\x05M\x02CQHx\x05\x0eSN1KLW\nRq\x14em\x14A9wp53z\x1bPO6dB02', 'xXci8I\x0cwrOk4DeB7C2Y1zs\x17Nu0PbMKTWlgE6\x04qVpo\x12\x17HdtUmn\x03F\x12ZJy\x15jSAfL9GQ\x1a\x0eR\x1cv\x0ea35', 'rKG\x11IfTXg\x14OQt\x0fVRJ\x12\x00LM\x1dmS\x19BnhE\x0ezoclWas\x16\x1b5xPFi2bwp6\x06C1jNAdk389\x01Yq4uDyZevHU7', 'ed\x14WF6Jpujmy\x149A\x0c5xDU0t\x0ecvw\r2r\x07bLMP\x144\x02SoB1ghO\x04\x18NlHTqCkVY7X3z\x11sZGIKRfQ\x1e8iaE', 'aqHZQK\tzFruJW98woROe2xs4mh\x1ebn0\x1bAkg1tN3Yl5v\x01\x19U\x0bSp7\x00iDXIfEj\x1c\x01\x08\x14TVdc6BCMP\x18yGL', '0Eu\x0e\x06iaqm\x18x\x03\x1bzUtpTo4knYOFwDb3NS9jPQ\x19ML7rVh5e\x11XB2RGWsIKvlH\x11gy6\x1dZ\x17CJ18\x05cfA\x02', 'gYONjJCzfqS\x15eVmG06\x1eKIMP\x152\x1d5\r8X7\x0f\x0ckWc\x0fsZTvwrH9RiLu4ABhnb1dtF\x01DQlx\x1cy\rapU\x1aEo', 'RWI9P3E4MQVo\x13phyD\x07160ax\x162tXK7\nTu\x1cBO\x0e\x185slbYfrz\nAeHkCigqw8ULZndGv\x0em\x0fNjJF\x1aS\x03', 'krsU4Xm3TV\x12IwjuZMY\x1d\x03\x1ayFiRG2q\x1d\x0b\x0cv\x1aC7LKgD8N\x14WHepEQ9tP\x1c\tJSOfh651l0\x13nAzcaxdbB', 'SfY9LKG5MIuWw7CVbB\x1a\x13l\x1a8kFd\x15Rjxvyo30UQ6a\x02HT\x1bZ\x14P4sD\x18N2eq\x03X\x01\x1cEhprA1tJg\x00inzOc', 'od\x07rSIfA37EUkKG8neBy621F4DHQ\x1aXsa\x0f59RJhTYcMj\x01\x1dZ\x04qvCzwLb0g\x1c\x0fu\x04i\x1eN\x15\x08WPOtlxmV', '5OC\x19X7axJ\x00jZAP2HuyS\x15Vqi08R\x17GvBoYIsTL3hbkE6ld\x1eKWm4tcNzrFUD9QMpn\x02\x08\x1bfe\x17\x1c\x1cw\x00g', '\x165\x01mI9n\x04RUADQhsHCktc\x16SL\x0b6ivZefgdaEb3\nxp\x14\x0c1wV\x03qBP7Yj0JFzGT\x02XW\x0524KoONury\x038M', 'T1K\x06\x10M9XAR\x19oySzUJhQmfV\x10\rL0B\x05Y4F3riNsnd\x12G8gv6I57\x03tw\x15\x1eajpxCZ\tlqHcbk2DPuE\x13WO', 'pwTaGWKzX\x00QY\x02\x08\x0bcxRDsj7SivUI\r2\x05Fl1\x0cn9oqZ0BOLA4N\reg5\x06fP\x08hHJMtbudE\x0fkVC3\x0386my', 'Qyd6FrfU\x0bK\x0eSx\x025ahWM3v\x11zPoRb82LXYk1wlu\x13g9BtEC\x0c\x03e\x00qOGDmVJ\x1c0\x1dnINj\x1d\x0c7ZcpiTA4H'
    ]
    for idx, chunk in enumerate(fucky):
        temp = charset
        for ch in chunk:
            try:
                temp = temp.replace(ch, '')
            except:
                pass
        if (len(flag) != len(fucky) ) or (flag[idx] != temp and len(temp) != 0) or (len(temp) == 0 and flag[idx] != '_'):
            result_label.config(text="this aint it bruh :wilted_rose:", fg="red")
            return
        else:
            continue
    
root = tk.Tk()
root.title("sneaky snek")
root.geometry("1200x400")
root.configure(bg="#1e1e1e")  

label = tk.Label(root, text="Whatssss the passsssword?", fg="lime", bg="#1e1e1e", font=("Arial", 24, "bold"))
label.pack(pady=(20, 5))
password_entry = tk.Entry(root, width=50, fg="lime", bg="#2e2e2e", insertbackground="lime",font=("Arial", 15))
password_entry.pack(pady=5)
submit_button = tk.Button(root, text="Submit", command=check, fg="black", bg="lime",font=("Arial", 10, "bold"), activebackground="#90ee90", relief='flat')
submit_button.pack(pady=10)
result_label = tk.Label(root, text="", fg="lime", bg="#1e1e1e", font=("Arial", 10, "bold"))
result_label.pack()
root.mainloop()