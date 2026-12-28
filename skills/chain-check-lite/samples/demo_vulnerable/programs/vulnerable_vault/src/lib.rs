// SYNTHETIC DEMO FIXTURE — INTENTIONALLY VULNERABLE FOR CHAIN-CHECK EVALUATION ONLY
use anchor_lang::prelude::*;
use anchor_lang::solana_program::program::invoke;

declare_id!("11111111111111111111111111111111");

#[program]
pub mod vulnerable_vault {
    use super::*;

    pub fn withdraw(ctx: Context<Withdraw>, amount: u128) -> Result<()> {
        let vault = &mut ctx.accounts.vault;
        // SOL-005: Narrowing cast + unchecked arithmetic
        let withdraw_u64 = amount as u64;
        vault.total_deposited = vault.total_deposited - withdraw_u64;

        // SOL-004: Arbitrary CPI without program ID validation
        let ix = anchor_lang::solana_program::instruction::Instruction {
            program_id: ctx.accounts.token_program.key(),
            accounts: vec![],
            data: vec![],
        };
        invoke(&ix, &[ctx.accounts.token_program.to_account_info()])?;

        // SOL-007: Legacy anchor_spl::token::transfer
        let _ = anchor_spl::token::transfer;
        Ok(())
    }
}

#[derive(Accounts)]
pub struct Withdraw<'info> {
    // SOL-006: init_if_needed reinitialization risk + SOL-003: seeds without bump
    #[account(init_if_needed, payer = authority, space = 8 + 40, seeds = [b"vault"])]
    pub vault: Account<'info, VaultState>,

    // SOL-001 & SOL-002: Missing Signer<'info> and missing /// CHECK: comment
    pub authority: UncheckedAccount<'info>,

    // SOL-002: UncheckedAccount without /// CHECK: or typed Program<'info, T>
    pub token_program: AccountInfo<'info>,
}

#[account]
pub struct VaultState {
    pub authority: Pubkey,
    pub total_deposited: u64,
}
