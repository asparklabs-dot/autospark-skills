// SPDX-License-Identifier: MIT
// SYNTHETIC DEMO FIXTURE — HARDENED CLEAN CONTRACT (EXPECTED VERDICT: SHIP)
pragma solidity ^0.8.24;

interface IPriceFeed {
    function latestRoundData()
        external
        view
        returns (uint80 roundId, int256 answer, uint256 startedAt, uint256 updatedAt, uint80 answeredInRound);
}

interface IERC20 {
    function balanceOf(address account) external view returns (uint256);
    function decimals() external view returns (uint8);
}

contract CleanVault {
    address public constant ARC_USDC = 0x3600000000000000000000000000000000000000;
    uint256 public constant MAX_STALENESS = 1 hours;

    address public owner;
    IPriceFeed public immutable priceFeed;
    bool private _locked;

    mapping(address => uint256) public balances;

    error Unauthorized();
    error ReentrantCall();
    error InsufficientBalance();
    error InvalidPrice();
    error StalePrice();
    error TransferFailed();

    modifier onlyOwner() {
        if (msg.sender != owner) revert Unauthorized();
        _;
    }

    modifier nonReentrant() {
        if (_locked) revert ReentrantCall();
        _locked = true;
        _;
        _locked = false;
    }

    constructor(address initialOwner, IPriceFeed feed) {
        owner = initialOwner;
        priceFeed = feed;
    }

    // CEI order + nonReentrant guard
    function withdraw(uint256 amount) external nonReentrant {
        uint256 userBal = balances[msg.sender];
        if (userBal < amount) revert InsufficientBalance();
        balances[msg.sender] = userBal - amount;
        (bool ok, ) = msg.sender.call{value: amount}("");
        if (!ok) revert TransferFailed();
    }

    // Validated Chainlink feed: positive answer + heartbeat staleness check
    function getValidatedPrice() external view returns (uint256) {
        (, int256 answer, , uint256 updatedAt, ) = priceFeed.latestRoundData();
        if (answer <= 0) revert InvalidPrice();
        if (updatedAt == 0 || block.timestamp - updatedAt > MAX_STALENESS) revert StalePrice();
        return uint256(answer);
    }

    // Single canonical 6-decimal ERC-20 USDC view on Arc (never sums native balance)
    function vaultUsdcBalance6Dec() external view returns (uint256) {
        return IERC20(ARC_USDC).balanceOf(address(this));
    }

    function setPaused(bool /* paused */) external onlyOwner {
        // Controlled strictly by onlyOwner
    }
}
