// HiddenValidator.java
// This class will be compiled, encrypted and embedded into the JAR.
// When decrypted and loaded at runtime it exposes a single method validate().

public class HiddenValidator {
    // The real license (the thing solvers must recover)
    private static final String LICENSE = "BPJS-0BYTE-2025!";

    // The flag printed when correct license is used
    private static final String FLAG = "BPJS{5f1fb21acc0689416d18dbf7e5dc9991}";

    public static boolean validate(String candidate) {
        if (candidate == null) return false;
        if (!candidate.matches("^BPJS-0BYTE-2025!$")) return false;
        return LICENSE.equals(candidate);
    }

    // Helper that prints the flag if validated.
    public static void reveal(String candidate) {
        if (validate(candidate)) {
            System.out.println("[*] Nice! Here is the flag:");
            System.out.println(FLAG);
        } else {
            System.out.println("[!] Invalid license.");
        }
    }
}
