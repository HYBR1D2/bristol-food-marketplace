# Test Case Mapping – Bristol Regional Food Network Marketplace

## Implemented Test Cases

| Test Case | Requirement | Implementation Evidence |
|---|---|---|
| TC-001 | Producer registration | Producer registration page creates CustomUser with PRODUCER role and ProducerProfile |
| TC-002 | Customer registration | Customer registration page creates CustomUser with CUSTOMER role and CustomerProfile |
| TC-003 | Product listing | Producers can add products with name, description, price, stock, category, allergens and organic status |
| TC-004 | Category browsing | Marketplace page includes category dropdown filter |
| TC-005 | Product search | Marketplace search checks product name, description and producer name |
| TC-006 | Shopping cart | Customers can add products to cart, update quantity and remove items |
| TC-007 | Single-producer checkout | Customer can checkout one producer’s products using mock payment |
| TC-008 | Multi-producer checkout | One customer order creates separate ProducerSubOrder records for different producers |
| TC-009 | Producer order dashboard | Producers can view incoming orders assigned only to them |
| TC-010 | Order status updates | Producers can update sub-order status and status history is recorded |
| TC-011 | Inventory update | Stock quantity reduces after checkout and producers can edit product stock |
| TC-012 | Weekly producer settlement | Delivered producer orders can generate settlement records with commission and producer payment |
| TC-013 | Food miles | Marketplace displays simple postcode-based food miles for each product |
| TC-014 | Organic filtering | Marketplace includes certified organic filter |
| TC-015 | Allergen warnings | Marketplace displays product allergens such as eggs and milk |
| TC-016 | Seasonal availability | Products include availability status such as In Season and Available |
| TC-021 | Customer order history | Customers can view previous orders and producer status |
| TC-022 | Security/authentication | Role-based access restricts customer, producer and unauthenticated pages |
| TC-025 | Commission reporting | Orders and settlements show 5% commission and 95% producer payment |

## Core System Flow

1. Producer registers.
2. Producer adds product.
3. Customer registers.
4. Customer browses/searches marketplace.
5. Customer adds products to cart.
6. Customer checks out using mock payment.
7. System creates order, order items and producer sub-orders.
8. Producer views incoming orders.
9. Producer updates order status.
10. Customer views order history.
11. Producer generates settlement for delivered orders.

## Security Evidence

- Customers cannot access producer product management pages.
- Customers cannot access producer order pages.
- Customers cannot access producer settlement pages.
- Unauthenticated users are redirected to login for cart access.
- Producers cannot buy products from their own producer account.
- Producers can only see their own sub-orders.