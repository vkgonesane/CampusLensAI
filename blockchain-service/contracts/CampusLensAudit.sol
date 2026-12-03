// SPDX-License-Identifier: MIT
pragma solidity ^0.8.28;

contract CampusLensAudit {

    address public immutable owner;
    uint256 public totalRecords;

    struct AuditRecord {
        bytes32 dataHash;
        uint256 timestamp;
        address recordedBy;
        bool exists;
    }

    mapping(bytes32 => AuditRecord) private records;

    event AuditRecorded(
        bytes32 indexed recordId,
        bytes32 dataHash,
        uint256 timestamp,
        address indexed recordedBy
    );

    modifier onlyOwner() {
        require(msg.sender == owner, "Unauthorized writer");
        _;
    }

    constructor() {
        owner = msg.sender;
    }

    function recordAudit(
        bytes32 recordId,
        bytes32 dataHash
    ) external onlyOwner {

        require(recordId != bytes32(0), "Invalid record ID");
        require(dataHash != bytes32(0), "Invalid hash");
        require(!records[recordId].exists, "Record already exists");

        records[recordId] = AuditRecord(
            dataHash,
            block.timestamp,
            msg.sender,
            true
        );

        totalRecords++;

        emit AuditRecorded(
            recordId,
            dataHash,
            block.timestamp,
            msg.sender
        );
    }

    function getRecord(
        bytes32 recordId
    ) external view returns (AuditRecord memory) {

        require(records[recordId].exists, "Record not found");

        return records[recordId];
    }

    function verifyRecord(
        bytes32 recordId,
        bytes32 dataHash
    ) external view returns (bool) {

        return records[recordId].exists &&
               records[recordId].dataHash == dataHash;
    }

    function recordExists(
        bytes32 recordId
    ) external view returns (bool) {

        return records[recordId].exists;
    }
}
