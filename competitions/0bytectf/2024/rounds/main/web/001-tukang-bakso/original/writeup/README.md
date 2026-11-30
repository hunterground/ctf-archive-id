# Writeup

- Ditemukan beberapa informasi yang dapat dimanfaatkan pada aplikasi: https://github.com/devbakso/Bakso-Web-Apps
- Informasi tersebut antara lain: `u: akang_bakso | p: BaksoJaya2024! | url: dev-sobakso.my.id`
- Login ke web 
- Terdapat file `main-8b92a10.js`
```
// const fetchActivityDataByUUID = () => {
// The API functionality is available, but the user interface (UI) has not yet been developed.
// };
```
- Untuk menemukan UUID lakukan pencarian menggunakan Web Archive ke url: dev-sobakso.my.id
```
$ waybackurls dev-sobakso.my.id
[...SNIP...]
http://dev-sobakso.my.id/api/activity_users
http://dev-sobakso.my.id/api/activity_users/650dfde6-17e3-47d4-960b-4e9a4a49a06c
http://dev-sobakso.my.id/api/activity_users/aabb9fe1-a319-4072-8cea-9d69ba78bc66
http://dev-sobakso.my.id/api/activity_users/b3d769ee-91c9-49f3-91c5-ff408da18d16
http://dev-sobakso.my.id/api/flag
http://dev-sobakso.my.id/api/users
[...SNIP...]
```
- Pada UUID `650dfde6-17e3-47d4-960b-4e9a4a49a06c` terdapat informasi user `kautsar`
- Login ke web `u: kautsar | p: BaksoJaya2024!`
- Ambil flag `/api/flag`
