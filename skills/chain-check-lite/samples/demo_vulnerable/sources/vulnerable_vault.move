// SYNTHETIC DEMO FIXTURE — INTENTIONALLY VULNERABLE FOR CHAIN-CHECK EVALUATION ONLY
module demo::vulnerable_vault {
    use sui::balance::{Self, Balance};
    use sui::coin::{Self, Coin};
    use sui::object::{Self, UID};
    use sui::random::{Random, RandomGenerator};
    use sui::sui::SUI;
    use sui::transfer;
    use sui::tx_context::{Self, TxContext};

    public struct Vault has key {
        id: UID,
        admin: address,
        balance: Balance<SUI>,
        fee_bps: u64,
    }

    // SUI-004: Transferable AdminCap with store and no revocation mechanism
    public struct AdminCap has key, store {
        id: UID,
    }

    fun init(ctx: &mut TxContext) {
        let vault = Vault {
            id: object::new(ctx),
            admin: tx_context::sender(ctx),
            balance: balance::zero(),
            fee_bps: 25,
        };
        transfer::share_object(vault);
        transfer::transfer(AdminCap { id: object::new(ctx) }, tx_context::sender(ctx));
    }

    // SUI-001: Unprotected shared-object mutation
    public fun set_fee(vault: &mut Vault, new_fee: u64) {
        vault.fee_bps = new_fee;
    }

    // SUI-002 + SUI-006 + SUI-007: tx_context::sender() admin check, unchecked split, missing event
    public fun withdraw(vault: &mut Vault, amount: u64, ctx: &mut TxContext): Coin<SUI> {
        assert!(tx_context::sender(ctx) == vault.admin, 0);
        coin::take(&mut vault.balance, amount, ctx)
    }

    // SUI-003: Unbound AdminCap (never verifies cap belongs to this vault's object::id)
    public fun emergency_pause(vault: &mut Vault, _cap: &AdminCap) {
        vault.fee_bps = 0;
    }

    // SUI-005: Public randomness function taking &Random and RandomGenerator
    public fun draw_winner(_vault: &mut Vault, _r: &Random, _rng: &mut RandomGenerator): u64 {
        42
    }
}
