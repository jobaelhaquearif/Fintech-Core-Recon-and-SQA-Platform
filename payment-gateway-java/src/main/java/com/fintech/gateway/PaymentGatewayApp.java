package com.fintech.gateway;

public class PaymentGatewayApp {
    public static void main(String[] args) {
        PaymentSwitchEngine switchEngine = new PaymentSwitchEngine();

        System.out.println("=== Fintech Core Payment Switch Simulation ===");

        // 1. Valid Card Transaction
        Transaction t1 = switchEngine.processPayment("RRN900001", "IDEMP-001", "VISA_CARD", 5000.00);
        System.out.println(t1);

        // 2. Duplicate Request with same Idempotency Key (Should be blocked)
        Transaction t1Dup = switchEngine.processPayment("RRN900002", "IDEMP-001", "VISA_CARD", 5000.00);
        System.out.println(t1Dup);

        // 3. MFS Transaction exceeding limit
        Transaction t2 = switchEngine.processPayment("RRN900003", "IDEMP-002", "MFS_WALLET", 150000.00);
        System.out.println(t2);

        // 4. Partial Refund & Over-Refund Guard Check
        System.out.println("Partial Refund (2000): " + switchEngine.processRefund("RRN900001", 2000.00));
        System.out.println("Over Refund (4000): " + switchEngine.processRefund("RRN900001", 4000.00));
        System.out.println("Final State of RRN900001: " + switchEngine.getLedger().get("RRN900001"));
    }
}
