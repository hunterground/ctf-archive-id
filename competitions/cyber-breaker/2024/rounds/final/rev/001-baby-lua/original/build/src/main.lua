function encrypt(input)
    local result = ""
    for i = 1, #input do
        local char = input:sub(i, i)
        local encrypted_char = string.char(string.byte(char) ~ i)
        result = result .. encrypted_char
    end
    return result
end

io.write("Validate ur flag: ")
local flag = io.read()

local encrypted_flag = encrypt(flag)

if encrypted_flag == "B@@6543s1ij>=j8$u%\'p\'/ {+\"#)*(.B\x17\x1a@A\x16EDMT" then
    print("Yeah, that's the correct flag!")
else
    print("Whoops, that's not the correct flag!")
end

