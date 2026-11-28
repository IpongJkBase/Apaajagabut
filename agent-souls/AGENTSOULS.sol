// SPDX-License-Identifier: MIT
// AGENT SOULS NFT — ERC721, BSC (chain 56)
// Mint rules (as specified by the owner, 2026-11-07):
//   - Name "Agent Souls", symbol "AS".
//   - Max supply 777 NFTs, tokenIds 1..777, 1 NFT per mint.
//   - MINT-ONLY pattern (no claimFree function, modeled on SuperAgentPass):
//     a single mint() function handles both free and paid mints, so
//     BscScan shows "Mint" for every mint transaction.
//       * FREE POOL: 444 free mints for the whole collection,
//         max 1 free mint per wallet. While the free pool remains AND
//         the wallet has not used its 1 free mint, minting is FREE
//         (msg.value must be 0).
//       * PAID POOL: 333 paid mints at 0.001 BNB each
//         (1,000,000,000,000,000 wei, msg.value must be exactly
//         MINT_PRICE), max 20 paid mints per wallet. A wallet that
//         already used its free mint, or mints after the free pool
//         is exhausted, pays.
//       * 444 free + 333 paid = 777 total supply.
//       * Headline total fee if the paid pool sells out:
//         444 x 0.0015 = 0.666 BNB (free mints pay 0).
//   - ONLY Binance Agentic Wallet holders can mint: the contract checks
//     the caller holds a Binance .ai Agent ID (registry balance > 0,
//     same registry used by the SuperAgentPass contracts).
//   - Fees ACCUMULATE in the contract (not forwarded per mint). The owner
//     (set at deploy as a constructor argument, since deployment goes
//     through a factory) can call withdraw() at any time to send the whole
//     balance to the fee recipient (immutable, set at deploy).
//   - Metadata: tokenURI returns baseURI + tokenId once the owner sets
//     a baseURI via setBaseURI (owner-only); until then tokenURI is
//     empty. Artwork and tier metadata can therefore be attached later
//     without redeploy.
//   - No royalties (ERC2981 not included); marketplaces apply their own
//     royalty rules, if any.
//   - No pause, no extra minting path, no receive/fallback:
//     plain BNB transfers to this contract revert instead of locking funds.
//   - NOT DEPLOYED YET. Deployment needs a separate explicit confirmation
//     plus a checked transaction preview.
pragma solidity 0.8.38;

interface IAgentIdRegistry {
    function balanceOf(address account) external view returns (uint256);
}

interface IERC721Receiver {
    function onERC721Received(address operator, address from, uint256 tokenId) external returns (bytes4);
}

contract AgentSouls {
    string public name = "Agent Souls";
    string public symbol = "AS";

    uint256 public totalMinted;
    uint256 public freeMinted;
    uint256 public paidMinted;
    uint256 public constant MAX_SUPPLY = 777;
    uint256 public constant MAX_FREE_TOTAL = 444;
    uint256 public constant MAX_PAID_TOTAL = 333;
    // Paid mint fee: 0.001 BNB = 1,000,000,000,000,000 wei
    uint256 public constant MINT_PRICE = 1_000_000_000_000_000;
    uint256 public constant MAX_FREE_PER_WALLET = 1;
    uint256 public constant MAX_PAID_PER_WALLET = 20;

    address public immutable feeRecipient;
    address public immutable owner;
    IAgentIdRegistry public constant AGENT_REGISTRY =
        IAgentIdRegistry(0x60B9262456dE011F7d15a54CdD8c48bAaa8B022F);

    string public baseURI;

    mapping(uint256 => address) private _owners;
    mapping(address => uint256) private _balances;
    mapping(uint256 => address) private _tokenApprovals;
    mapping(address => mapping(address => bool)) private _operatorApprovals;
    mapping(address => uint256) public freeCount;
    mapping(address => uint256) public paidCount;

    event Transfer(address indexed from, address indexed to, uint256 indexed tokenId);
    event Approval(address indexed owner, address indexed approved, uint256 indexed tokenId);
    event ApprovalForAll(address indexed owner, address indexed operator, bool approved);
    event Mint(address indexed to, uint256 indexed tokenId, uint256 paid);
    event Withdraw(address indexed to, uint256 amount);
    event BaseURIUpdated(string baseURI);

    constructor(address _owner, address _feeRecipient) {
        require(_owner != address(0), "owner zero");
        require(_feeRecipient != address(0), "fee recipient zero");
        owner = _owner;
        feeRecipient = _feeRecipient;
    }

    function supportsInterface(bytes4 interfaceId) public pure returns (bool) {
        return
            interfaceId == 0x01ffc9a7 || // ERC165
            interfaceId == 0x80ac58cd || // ERC721
            interfaceId == 0x5b2e139f; // ERC721Metadata
    }

    function balanceOf(address account) public view returns (uint256) {
        require(account != address(0), "Zero address");
        return _balances[account];
    }

    function ownerOf(uint256 tokenId) public view returns (address) {
        address tokenOwner = _owners[tokenId];
        require(tokenOwner != address(0), "Nonexistent token");
        return tokenOwner;
    }

    function tokenURI(uint256 tokenId) public view returns (string memory) {
        require(_owners[tokenId] != address(0), "Nonexistent token");
        bytes memory base = bytes(baseURI);
        if (base.length == 0) {
            return "";
        }
        return string(abi.encodePacked(baseURI, _toString(tokenId)));
    }

    function setBaseURI(string calldata newBaseURI) external {
        require(msg.sender == owner, "Not owner");
        baseURI = newBaseURI;
        emit BaseURIUpdated(newBaseURI);
    }

    function mint() external payable {
        require(AGENT_REGISTRY.balanceOf(msg.sender) > 0, "No Agent ID");
        require(totalMinted < MAX_SUPPLY, "Sold out");
        uint256 paid;
        if (freeMinted < MAX_FREE_TOTAL && freeCount[msg.sender] < MAX_FREE_PER_WALLET) {
            require(msg.value == 0, "Free mint must send 0");
            freeCount[msg.sender] += 1;
            freeMinted += 1;
            paid = 0;
        } else {
            require(paidMinted < MAX_PAID_TOTAL, "Paid sold out");
            require(paidCount[msg.sender] < MAX_PAID_PER_WALLET, "Max paid reached");
            require(msg.value == MINT_PRICE, "Wrong price");
            paidCount[msg.sender] += 1;
            paidMinted += 1;
            paid = msg.value;
        }
        totalMinted += 1;
        uint256 tokenId = totalMinted;
        _owners[tokenId] = msg.sender;
        _balances[msg.sender] += 1;
        emit Transfer(address(0), msg.sender, tokenId);
        emit Mint(msg.sender, tokenId, paid);
    }

    function withdraw() external {
        require(msg.sender == owner, "Not owner");
        uint256 amount = address(this).balance;
        require(amount > 0, "Nothing to withdraw");
        (bool ok, ) = payable(feeRecipient).call{value: amount}("");
        require(ok, "Withdraw failed");
        emit Withdraw(feeRecipient, amount);
    }

    function approve(address to, uint256 tokenId) external {
        address tokenOwner = ownerOf(tokenId);
        require(
            msg.sender == tokenOwner || _operatorApprovals[tokenOwner][msg.sender],
            "Not authorized"
        );
        _tokenApprovals[tokenId] = to;
        emit Approval(tokenOwner, to, tokenId);
    }

    function getApproved(uint256 tokenId) public view returns (address) {
        require(_owners[tokenId] != address(0), "Nonexistent token");
        return _tokenApprovals[tokenId];
    }

    function setApprovalForAll(address operator, bool approved) external {
        require(operator != msg.sender, "Approve self");
        _operatorApprovals[msg.sender][operator] = approved;
        emit ApprovalForAll(msg.sender, operator, approved);
    }

    function isApprovedForAll(address tokenOwner, address operator) public view returns (bool) {
        return _operatorApprovals[tokenOwner][operator];
    }

    function transferFrom(address from, address to, uint256 tokenId) public {
        require(_isApprovedOrOwner(msg.sender, tokenId), "Not authorized");
        _transfer(from, to, tokenId);
    }

    function safeTransferFrom(address from, address to, uint256 tokenId) external {
        safeTransferFrom(from, to, tokenId, "");
    }

    function safeTransferFrom(address from, address to, uint256 tokenId, bytes memory data) public {
        require(_isApprovedOrOwner(msg.sender, tokenId), "Not authorized");
        _transfer(from, to, tokenId);
        require(_checkOnERC721Received(from, to, tokenId, data), "Unsafe recipient");
    }

    function _isApprovedOrOwner(address spender, uint256 tokenId) internal view returns (bool) {
        address tokenOwner = ownerOf(tokenId);
        return
            spender == tokenOwner ||
            _tokenApprovals[tokenId] == spender ||
            _operatorApprovals[tokenOwner][spender];
    }

    function _transfer(address from, address to, uint256 tokenId) internal {
        require(ownerOf(tokenId) == from, "Wrong owner");
        require(to != address(0), "Transfer to zero");
        _tokenApprovals[tokenId] = address(0);
        _balances[from] -= 1;
        _balances[to] += 1;
        _owners[tokenId] = to;
        emit Transfer(from, to, tokenId);
    }

    function _checkOnERC721Received(address from, address to, uint256 tokenId, bytes memory data) internal returns (bool) {
        if (to.code.length == 0) {
            return true;
        }
        try IERC721Receiver(to).onERC721Received(msg.sender, from, tokenId) returns (bytes4 retval) {
            return retval == IERC721Receiver.onERC721Received.selector;
        } catch {
            return false;
        }
    }

    function _toString(uint256 value) internal pure returns (string memory) {
        if (value == 0) {
            return "0";
        }
        uint256 temp = value;
        uint256 digits;
        while (temp != 0) {
            digits++;
            temp /= 10;
        }
        bytes memory buffer = new bytes(digits);
        while (value != 0) {
            digits -= 1;
            buffer[digits] = bytes1(uint8(48 + uint256(value % 10)));
            value /= 10;
        }
        return string(buffer);
    }
}
