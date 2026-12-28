// SPDX-License-Identifier: MIT
// SYNTHETIC DEMO FIXTURE — INTENTIONALLY VULNERABLE FOR CHAIN-CHECK EVALUATION ONLY
pragma solidity ^0.8.24;

interface IPriceFeed {
    function latestRoundData()
        external
        view
        returns (uint80, int256 answer, uint256, uint256 updatedAt, uint80);
}

interface IUniswapV3Pool {
    function slot0() external view returns (uint160 sqrtPriceX96, int24, uint16, uint16, uint16, uint8, bool);
}

interface IERC20 {
    function balanceOf(address account) external view returns (uint256);
}

contract VulnerableVault {
    address public constant ARC_USDC = 0x3600000000000000000000000000000000000000;
    address public owner;
    IPriceFeed public feed;
    IUniswapV3Pool public pool;
    mapping(address => uint256) public balances;

    function initialize(address _owner, IPriceFeed _feed, IUniswapV3Pool _pool) external {
        owner = _owner;
        feed = _feed;
        pool = _pool;
    }

    // EVM-001: CEI violation / reentrancy without nonReentrant
    function withdraw(uint256 amount) external {
        require(balances[msg.sender] >= amount, "Insufficient");
        (bool ok, ) = msg.sender.call{value: amount}("");
        require(ok, "Transfer failed");
        balances[msg.sender] -= amount;
    }

    // EVM-002: Chainlink latestRoundData() missing answer > 0 and updatedAt staleness checks
    function getOraclePrice() external view returns (int256) {
        (, int256 answer, , , ) = feed.latestRoundData();
        return answer;
    }

    // EVM-003: DEX spot price oracle manipulation
    function getCollateralQuote() external view returns (uint160) {
        (uint160 sqrtPriceX96, , , , , , ) = pool.slot0();
        return sqrtPriceX96;
    }

    // EVM-004: Arc native (18-dec) + ERC-20 USDC (6-dec) duality double-count
    function totalVaultUsdc() external view returns (uint256) {
        return address(this).balance + IERC20(ARC_USDC).balanceOf(address(this));
    }

    // EVM-005: Unprotected UUPS upgrade hook
    function _authorizeUpgrade(address newImplementation) internal {}

    // EVM-006: tx.origin authentication & arbitrary delegatecall
    function executeAdmin(address target, bytes calldata payload) external {
        require(tx.origin == owner, "Not owner");
        (bool ok, ) = target.delegatecall(payload);
        require(ok, "Delegatecall failed");
    }
}
