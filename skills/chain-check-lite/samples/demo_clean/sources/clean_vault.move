// SYNTHETIC DEMO FIXTURE — HARDENED CLEAN SUI MOVE MODULE (EXPECTED VERDICT: SHIP)
module demo::clean_vault {
    use sui::balance::{Self, Balance};
    use sui::coin::{Self, Coin};
    use sui::event;
    use sui::object::{Self, ID, UID};
    use sui::random::{Self, Random};
    use sui::sui::SUI;
    use sui::transfer;
    use sui::tx_context::{Self, TxContext};

    const ENotAuthorized: u64 = 0;
    const EInvalidAmount: u64 = 1;
    const ERevokedCap: u64 = 2;

    public struct Vault has key {
        id: UID,
        balance: Balance<SUI>,
        fee_bps: u64,
        min_version: u64,
    }

    // Non-transferable capability (no `store`) bound to vault_id with version revocation support
    public struct AdminCap has key {
        id: UID,
        vault_id: ID,
        cap_version: u64,
    }

    public struct Withdrawn has copy, drop {
        vault_id: ID,
        amount: u64,
    }

    public struct FeeUpdated has copy, drop {
        vault_id: ID,
        new_fee_bps: u64,
    }

    fun init(ctx: &mut TxContext) {
        let vault = Vault {
            id: object::new(ctx),
            balance: balance::zero(),
            fee_bps: 25,
            min_version: 1,
        };
        let cap = AdminCap {
            id: object::new(ctx),
            vault_id: object::id(&vault),
            cap_version: 1,
        };
        transfer::share_object(vault);
        transfer::transfer(cap, tx_context::sender(ctx));
    }

    public fun set_fee(vault: &mut Vault, cap: &AdminCap, new_fee_bps: u64) {
        assert!(cap.vault_id == object::id(vault), ENotAuthorized);
        assert!(cap.cap_version >= vault.min_version, ERevokedCap);
        vault.fee_bps = new_fee_bps;
        event::emit(FeeUpdated { vault_id: object::id(vault), new_fee_bps });
    }

    public fun withdraw(
        vault: &mut Vault,
        cap: &AdminCap,
        amount: u64,
        ctx: &mut TxContext,
    ): Coin<SUI> {
        assert!(cap.vault_id == object::id(vault), ENotAuthorized);
        assert!(cap.cap_version >= vault.min_version, ERevokedCap);
        assert!(amount > 0 && balance::value(&vault.balance) >= amount, EInvalidAmount);
        event::emit(Withdrawn { vault_id: object::id(vault), amount });
        coin::take(&mut vault.balance, amount, ctx)
    }

    public fun destroy_cap(cap: AdminCap) {
        let AdminCap { id, vault_id: _, cap_version: _ } = cap;
        object::delete(id);
    }

    // Private entry fun taking &Random and creating generator internally
    entry fun draw_winner(r: &Random, ctx: &mut TxContext) {
        let mut _gen = random::new_generator(r, ctx);
    }
}
