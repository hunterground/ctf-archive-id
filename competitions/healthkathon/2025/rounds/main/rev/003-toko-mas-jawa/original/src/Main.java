// Main.java
// Loads an encrypted class resource, decrypts it, defines the class, and calls HiddenValidator.reveal(arg)

import javax.crypto.Cipher;
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.SecretKeySpec;
import java.io.*;
import java.lang.reflect.Method;
import java.security.MessageDigest;

public class Main {
    // Two parts used to derive the AES key (these are visible in the class file)
    private static final String PART_A = "bpjs-2025";
    private static final String PART_B = "0byte-ctf";

    // IV used for AES-CBC (16 bytes) - shown here as hex so solver can find it in the class
    private static final String IV_HEX = "3a7f1342dd532ff319ae92f4820edf65";

    public static void main(String[] args) throws Exception {
        String candidate = args.length > 0 ? args[0] : "";
        // load encrypted resource from JAR
        byte[] enc = loadResource("/data.enc");
        if (enc == null) {
            System.err.println("[!] data.enc not found in JAR; did you build correctly?");
            return;
        }

        byte[] key = deriveKey(PART_A, PART_B); // AES-128 key (first 16 bytes of SHA-256)
        byte[] iv = hexToBytes(IV_HEX);

        byte[] classBytes = aesCbcDecrypt(enc, key, iv);

        // define class from bytes via custom ClassLoader
        Class<?> hiddenClass = new DynamicClassLoader().defineClassFromBytes("HiddenValidator", classBytes);

        // call HiddenValidator.reveal(candidate)
        Method reveal = hiddenClass.getMethod("reveal", String.class);
        reveal.invoke(null, candidate);
    }

    private static byte[] loadResource(String path) throws IOException {
        InputStream is = Main.class.getResourceAsStream(path);
        if (is == null) return null;
        ByteArrayOutputStream bout = new ByteArrayOutputStream();
        byte[] buf = new byte[4096];
        int r;
        while ((r = is.read(buf)) != -1) bout.write(buf, 0, r);
        return bout.toByteArray();
    }

    private static byte[] deriveKey(String a, String b) throws Exception {
        MessageDigest sha = MessageDigest.getInstance("SHA-256");
        sha.update((a + b).getBytes("UTF-8"));
        byte[] digest = sha.digest();
        byte[] key16 = new byte[16];
        System.arraycopy(digest, 0, key16, 0, 16);
        return key16; // AES-128
    }

    private static byte[] aesCbcDecrypt(byte[] data, byte[] key, byte[] iv) throws Exception {
        Cipher c = Cipher.getInstance("AES/CBC/PKCS5Padding");
        SecretKeySpec ks = new SecretKeySpec(key, "AES");
        IvParameterSpec ivp = new IvParameterSpec(iv);
        c.init(Cipher.DECRYPT_MODE, ks, ivp);
        return c.doFinal(data);
    }

    private static byte[] hexToBytes(String hex) {
        if (hex.length() % 2 != 0) throw new IllegalArgumentException("Invalid hex");
        byte[] b = new byte[hex.length() / 2];
        for (int i = 0; i < b.length; i++) {
            int hi = Character.digit(hex.charAt(i*2), 16);
            int lo = Character.digit(hex.charAt(i*2+1), 16);
            b[i] = (byte)((hi << 4) + lo);
        }
        return b;
    }

    // tiny dynamic class loader
    public static class DynamicClassLoader extends ClassLoader {
        public Class<?> defineClassFromBytes(String name, byte[] b) {
            return defineClass(name, b, 0, b.length);
        }
    }
}
