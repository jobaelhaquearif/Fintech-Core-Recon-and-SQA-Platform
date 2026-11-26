package com.fintech.sqa;

import com.fintech.gateway.PaymentSwitchEngine;
import com.fintech.gateway.Transaction;
import java.io.FileWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.List;

public class PaymentSwitchSqaTest {

    private static int passed = 0;
    private static int failed = 0;
    private static final List<String> testLogs = new ArrayList<>();

    public static void main(String[] args) {
        System.out.println("=== Running Automated Financial SQA Test Suite ===");

        testApprovedCardPayment();
        testIdempotencyDuplicateGuard();
        testTransactionLimitEnforcement();
        testPartialAndFullRefundLifecycle();
        testOverRefundPrevention();

        System.out.println("\n=== SQA Execution Summary ===");
        System.out.printf("Total Executed: %d | Passed: %d | Failed: %d%n", (passed + failed), passed, failed);

        exportJsonReport();

        if (failed > 0) {
            System.exit(1);
        }
    }

    private static void testApprovedCardPayment() {
        PaymentSwitchEngine engine = new PaymentSwitchEngine();
        Transaction txn = engine.processPayment("RRN-QA-01", "KEY-QA-01", "VISA_CARD", 1500.00);
        assertCondition("TC-01: Valid Card Payment Approval (ISO-00)",
                "APPROVED".equals(txn.getStatus()) && "00".equals(txn.getResponseCode()));
    }

    private static void testIdempotencyDuplicateGuard() {
        PaymentSwitchEngine engine = new PaymentSwitchEngine();
        engine.processPayment("RRN-QA-02A", "KEY-DUP-99", "MFS_WALLET", 2500.00);
        Transaction duplicate = engine.processPayment("RRN-QA-02B", "KEY-DUP-99", "MFS_WALLET", 2500.00);
        assertCondition("TC-02: Idempotency Duplicate Prevention (ISO-94)",
                "REJECTED_DUPLICATE".equals(duplicate.getStatus()) && "94".equals(duplicate.getResponseCode()));
    }

    private static void testTransactionLimitEnforcement() {
        PaymentSwitchEngine engine = new PaymentSwitchEngine();
        Transaction txn = engine.processPayment("RRN-QA-03", "KEY-QA-03", "NPSB_IBFT", 250000.00);
        assertCondition("TC-03: Max Transaction Limit Enforcement (ISO-61)",
                "DECLINED_LIMIT_EXCEEDED".equals(txn.getStatus()) && "61".equals(txn.getResponseCode()));
    }

    private static void testPartialAndFullRefundLifecycle() {
        PaymentSwitchEngine engine = new PaymentSwitchEngine();
        engine.processPayment("RRN-QA-04", "KEY-QA-04", "MASTERCARD", 10000.00);
        String res1 = engine.processRefund("RRN-QA-04", 4000.00);
        String res2 = engine.processRefund("RRN-QA-04", 6000.00);
        Transaction updated = engine.getLedger().get("RRN-QA-04");
        assertCondition("TC-04: Partial & Full Refund State Transition",
                res1.startsWith("REFUND_APPROVED") && res2.startsWith("REFUND_APPROVED")
                        && "FULLY_REFUNDED".equals(updated.getStatus()));
    }

    private static void testOverRefundPrevention() {
        PaymentSwitchEngine engine = new PaymentSwitchEngine();
        engine.processPayment("RRN-QA-05", "KEY-QA-05", "VISA_CARD", 3000.00);
        String res = engine.processRefund("RRN-QA-05", 3500.00);
        assertCondition("TC-05: Over-Refund Vulnerability Block (ISO-61)",
                res.startsWith("REFUND_FAILED"));
    }

    private static void assertCondition(String testName, boolean condition) {
        if (condition) {
            passed++;
            System.out.println("[PASS] " + testName);
            testLogs.add(String.format("{\"test\": \"%s\", \"status\": \"PASS\"}", testName));
        } else {
            failed++;
            System.err.println("[FAIL] " + testName);
            testLogs.add(String.format("{\"test\": \"%s\", \"status\": \"FAIL\"}", testName));
        }
    }

    private static void exportJsonReport() {
        try {
            Files.createDirectories(Paths.get("qa-automation-java/output"));
            String json = String.format(
                "{\n  \"suite\": \"Fintech Core Payment SQA Suite\",\n  \"total\": %d,\n  \"passed\": %d,\n  \"failed\": %d,\n  \"release_gate\": \"%s\",\n  \"cases\": [\n    %s\n  ]\n}",
                (passed + failed), passed, failed, (failed == 0 ? "GO" : "NO-GO"), String.join(",\n    ", testLogs)
            );
            try (FileWriter writer = new FileWriter("qa-automation-java/output/qa-test-results.json")) {
                writer.write(json);
            }
        } catch (IOException e) {
            System.err.println("Failed to export QA JSON report: " + e.getMessage());
        }
    }
}