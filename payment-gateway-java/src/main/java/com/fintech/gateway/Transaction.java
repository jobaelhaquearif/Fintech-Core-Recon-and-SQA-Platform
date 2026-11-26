package com.fintech.gateway;

import java.time.LocalDateTime;

public class Transaction {
    private final String rrn;
    private final String idempotencyKey;
    private final String channel;
    private final double amount;
    private double refundedAmount;
    private String status;
    private String responseCode;
    private final LocalDateTime timestamp;

    public Transaction(String rrn, String idempotencyKey, String channel, double amount) {
        this.rrn = rrn;
        this.idempotencyKey = idempotencyKey;
        this.channel = channel;
        this.amount = amount;
        this.refundedAmount = 0.0;
        this.status = "PENDING";
        this.responseCode = "99";
        this.timestamp = LocalDateTime.now();
    }

    public String getRrn() { return rrn; }
    public String getIdempotencyKey() { return idempotencyKey; }
    public String getChannel() { return channel; }
    public double getAmount() { return amount; }
    public double getRefundedAmount() { return refundedAmount; }
    public void addRefundedAmount(double refund) { this.refundedAmount += refund; }
    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }
    public String getResponseCode() { return responseCode; }
    public void setResponseCode(String responseCode) { this.responseCode = responseCode; }

    @Override
    public String toString() {
        return String.format("[%s] RRN=%s | Channel=%s | Amt=%.2f | Refunded=%.2f | Status=%s (ISO-%s)",
                timestamp, rrn, channel, amount, refundedAmount, status, responseCode);
    }
}
