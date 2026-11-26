package com.fintech.gateway;

import java.util.HashMap;
import java.util.Map;

public class PaymentSwitchEngine {
    private final Map<String, Transaction> ledgerByRrn = new HashMap<>();
    private final Map<String, Transaction> idempotencyStore = new HashMap<>();

    public Transaction processPayment(String rrn, String idempotencyKey, String channel, double amount) {
        // 1. Idempotency / Double-Spend Protection
        if (idempotencyStore.containsKey(idempotencyKey)) {
            Transaction duplicate = new Transaction(rrn, idempotencyKey, channel, amount);
            duplicate.setStatus("REJECTED_DUPLICATE");
            duplicate.setResponseCode("94"); // ISO-8583: Duplicate Transmission
            return duplicate;
        }

        Transaction txn = new Transaction(rrn, idempotencyKey, channel, amount);

        // 2. Business Rules & ISO-8583 Response Simulation
        if (amount <= 0) {
            txn.setStatus("DECLINED_INVALID_AMOUNT");
            txn.setResponseCode("13"); // Invalid Amount
        } else if (amount > 100000.00) {
            txn.setStatus("DECLINED_LIMIT_EXCEEDED");
            txn.setResponseCode("61"); // Exceeds Withdrawal/Transaction Limit
        } else {
            txn.setStatus("APPROVED");
            txn.setResponseCode("00"); // Approved
        }

        ledgerByRrn.put(rrn, txn);
        idempotencyStore.put(idempotencyKey, txn);
        return txn;
    }

    public String processRefund(String rrn, double refundAmount) {
        Transaction txn = ledgerByRrn.get(rrn);
        if (txn == null) {
            return "REFUND_FAILED: RRN Not Found (ISO-25)";
        }
        if (!"APPROVED".equals(txn.getStatus()) && !"PARTIALLY_REFUNDED".equals(txn.getStatus())) {
            return "REFUND_FAILED: Original Transaction Not Eligible (ISO-12)";
        }
        if (refundAmount <= 0 || (txn.getRefundedAmount() + refundAmount) > txn.getAmount()) {
            return "REFUND_FAILED: Refund Amount Exceeds Available Balance (ISO-61)";
        }

        txn.addRefundedAmount(refundAmount);
        if (Double.compare(txn.getRefundedAmount(), txn.getAmount()) == 0) {
            txn.setStatus("FULLY_REFUNDED");
        } else {
            txn.setStatus("PARTIALLY_REFUNDED");
        }
        return "REFUND_APPROVED: ISO-00 | Total Refunded = " + txn.getRefundedAmount();
    }

    public Map<String, Transaction> getLedger() {
        return ledgerByRrn;
    }
}
